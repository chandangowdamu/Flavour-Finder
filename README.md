# Savoria Restaurant

A restaurant food-ordering website built with HTML, CSS, JavaScript, Python Flask, and MySQL.

## Features

- Home, About, Menu, Cart, Checkout, and Contact pages
- Search and category filtering for food items
- Cart quantity controls saved in the browser
- Prices shown in Indian rupees
- UPI, Card, and Cash on Delivery options
- Orders and contact messages saved in MySQL
- Bangalore restaurant address and map

## Setup

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:

   ```text
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install the required packages:

   ```text
   pip install -r requirements.txt
   ```

5. Create the database tables and menu data:

   ```text
   mysql -u root -p < schema.sql
   ```

6. Set your MySQL details:

   ```text
   set MYSQL_HOST=localhost
   set MYSQL_PORT=3306
   set MYSQL_USER=root
   set MYSQL_PASSWORD=your_password
   set MYSQL_DATABASE=savoria
   ```

7. Start the website:

   ```text
   python app.py
   ```

8. Open `http://127.0.0.1:5000` in your browser.

## Project files

- `app.py` - Flask website and API
- `templates/` - HTML pages
- `static/css/styles.css` - Website styling
- `static/js/app.js` - Cart, filters, and forms
- `static/images/` - Food and restaurant images
- `schema.sql` - MySQL database tables and menu items
- `requirements.txt` - Python packages

## Contact address

12, Richmond Road, Bengaluru, Karnataka 560025
