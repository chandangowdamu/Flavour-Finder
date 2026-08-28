import os
from decimal import Decimal
from flask import Flask, jsonify, render_template, request

try:
    import mysql.connector
except ImportError:
    mysql = None

app = Flask(__name__)
SEED = [
    (1, 'Butter Chicken', 'Tender chicken in a rich, creamy tomato-based sauce with aromatic spices', 14.99, 'Non-Veg', 'food-1.jpg', True),
    (2, 'Vegetable Biryani', 'Fragrant basmati rice cooked with seasonal vegetables and whole spices', 11.99, 'Veg', 'food-2.jpg', True),
    (3, 'Chocolate Lava Cake', 'Warm molten chocolate cake served with vanilla ice cream', 8.99, 'Desserts', 'food-3.jpg', True),
    (4, 'Mango Lassi', 'Refreshing yogurt-based mango drink blended with cardamom', 4.99, 'Beverages', 'food-4.jpg', False),
    (5, 'Tandoori Chicken', 'Juicy chicken marinated in yogurt and spices, grilled in tandoor', 13.99, 'Non-Veg', 'food-5.jpg', False),
    (6, 'Paneer Tikka Masala', 'Cottage cheese cubes in a spiced tomato and onion gravy', 12.99, 'Veg', 'food-6.jpg', True),
    (7, 'Gulab Jamun', 'Soft milk dumplings soaked in rose-flavored sugar syrup', 5.99, 'Desserts', 'food-7.jpg', False),
    (8, 'Masala Chai', 'Traditional Indian spiced tea with ginger and cardamom', 3.99, 'Beverages', 'food-8.jpg', False),
]

def connection():
    if mysql is None or not os.getenv('MYSQL_HOST'):
        return None
    return mysql.connector.connect(host=os.getenv('MYSQL_HOST'), port=int(os.getenv('MYSQL_PORT', 3306)), user=os.getenv('MYSQL_USER', 'root'), password=os.getenv('MYSQL_PASSWORD', ''), database=os.getenv('MYSQL_DATABASE', 'savoria'))

def get_menu():
    db = None
    try:
        db = connection()
        if db:
            cursor = db.cursor(dictionary=True)
            cursor.execute('SELECT id,name,description,price,category,image,featured FROM menu_items ORDER BY id')
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                return [{**row, 'price': float(row['price'])} for row in rows]
    except Exception:
        app.logger.warning('Using seed menu because MySQL is unavailable', exc_info=True)
    finally:
        if db and db.is_connected():
            db.close()
    return [dict(zip(('id','name','description','price','category','image','featured'), item)) for item in SEED]

@app.context_processor
def shared_data():
    return {'menu': get_menu()}

@app.route('/')
def home(): return render_template('index.html', page='home')
@app.route('/about')
def about(): return render_template('about.html', page='about')
@app.route('/menu')
def menu(): return render_template('menu.html', page='menu')
@app.route('/cart')
def cart(): return render_template('cart.html', page='cart')
@app.route('/checkout')
def checkout(): return render_template('checkout.html', page='checkout')
@app.route('/contact')
def contact(): return render_template('contact.html', page='contact')

@app.get('/api/menu')
def api_menu(): return jsonify(get_menu())

@app.post('/api/orders')
def order():
    data = request.get_json(silent=True) or {}
    name, phone, address = (str(data.get(key, '')).strip() for key in ('name', 'phone', 'address'))
    payment, requested = str(data.get('payment', '')).lower(), data.get('items', [])
    if not name or len(phone) < 10 or len(address) < 5 or payment not in {'upi', 'card', 'cod'} or not requested:
        return jsonify(error='Please provide valid order details.'), 400
    products = {str(item['id']): item for item in get_menu()}
    total = Decimal('0')
    verified = []
    try:
        for row in requested:
            product, quantity = products.get(str(row.get('id'))), int(row.get('quantity', 0))
            if not product or quantity < 1 or quantity > 99: raise ValueError
            price = Decimal(str(product['price']))
            total += price * quantity
            verified.append((product, quantity, price))
    except (ValueError, TypeError):
        return jsonify(error='One or more cart items are invalid.'), 400
    db = None
    try:
        db = connection()
        if db:
            cursor = db.cursor()
            cursor.execute('INSERT INTO orders (customer_name,phone,address,payment_method,total,status) VALUES (%s,%s,%s,%s,%s,%s)', (name, phone, address, payment, total, 'confirmed'))
            order_id = cursor.lastrowid
            cursor.executemany('INSERT INTO order_items (order_id,menu_item_id,quantity,unit_price) VALUES (%s,%s,%s,%s)', [(order_id, p['id'], q, price) for p, q, price in verified])
            db.commit()
            cursor.close()
        else:
            order_id = None
    except Exception:
        if db: db.rollback()
        app.logger.warning('Could not save order to MySQL', exc_info=True)
        order_id = None
    finally:
        if db and db.is_connected(): db.close()
    return jsonify(message='Order placed successfully', order_id=order_id, total=float(total))

@app.post('/api/contact')
def contact_api():
    data = request.get_json(silent=True) or {}
    name, email, message = (str(data.get(key, '')).strip() for key in ('name', 'email', 'message'))
    if not name or '@' not in email or not message:
        return jsonify(error='Please provide valid contact details.'), 400
    db = None
    try:
        db = connection()
        if db:
            cursor = db.cursor()
            cursor.execute('INSERT INTO contact_messages (name,email,message) VALUES (%s,%s,%s)', (name, email, message))
            db.commit()
            cursor.close()
    except Exception:
        if db: db.rollback()
        app.logger.warning('Could not save message to MySQL', exc_info=True)
    finally:
        if db and db.is_connected(): db.close()
    return jsonify(message='Message sent successfully')

@app.errorhandler(404)
def missing(_error): return render_template('404.html', page=''), 404

if __name__ == '__main__': app.run(debug=True)
