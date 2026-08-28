CREATE DATABASE IF NOT EXISTS flavor_finder;
USE flavor_finder;

CREATE TABLE IF NOT EXISTS menu_items (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(120) NOT NULL,
  description VARCHAR(500) NOT NULL,
  price DECIMAL(10, 2) NOT NULL,
  category ENUM('Veg', 'Non-Veg', 'Desserts', 'Beverages') NOT NULL,
  image VARCHAR(255) NOT NULL,
  featured BOOLEAN DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS orders (
  id INT PRIMARY KEY AUTO_INCREMENT,
  customer_name VARCHAR(100) NOT NULL,
  phone VARCHAR(20) NOT NULL,
  address VARCHAR(500) NOT NULL,
  payment_method ENUM('upi', 'card', 'cod') NOT NULL,
  total DECIMAL(10, 2) NOT NULL,
  status VARCHAR(30) NOT NULL DEFAULT 'confirmed',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS order_items (
  id INT PRIMARY KEY AUTO_INCREMENT,
  order_id INT NOT NULL,
  menu_item_id INT NOT NULL,
  quantity INT NOT NULL,
  unit_price DECIMAL(10, 2) NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
  FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
);

CREATE TABLE IF NOT EXISTS contact_messages (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(255) NOT NULL,
  message VARCHAR(1000) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO menu_items (id, name, description, price, category, image, featured) VALUES
(1, 'Butter Chicken', 'Tender chicken in a rich, creamy tomato-based sauce with aromatic spices', 14.99, 'Non-Veg', 'food-1.jpg', TRUE),
(2, 'Vegetable Biryani', 'Fragrant basmati rice cooked with seasonal vegetables and whole spices', 11.99, 'Veg', 'food-2.jpg', TRUE),
(3, 'Chocolate Lava Cake', 'Warm molten chocolate cake served with vanilla ice cream', 8.99, 'Desserts', 'food-3.jpg', TRUE),
(4, 'Mango Lassi', 'Refreshing yogurt-based mango drink blended with cardamom', 4.99, 'Beverages', 'food-4.jpg', FALSE),
(5, 'Tandoori Chicken', 'Juicy chicken marinated in yogurt and spices, grilled in tandoor', 13.99, 'Non-Veg', 'food-5.jpg', FALSE),
(6, 'Paneer Tikka Masala', 'Cottage cheese cubes in a spiced tomato and onion gravy', 12.99, 'Veg', 'food-6.jpg', TRUE),
(7, 'Gulab Jamun', 'Soft milk dumplings soaked in rose-flavored sugar syrup', 5.99, 'Desserts', 'food-7.jpg', FALSE),
(8, 'Masala Chai', 'Traditional Indian spiced tea with ginger and cardamom', 3.99, 'Beverages', 'food-8.jpg', FALSE)
ON DUPLICATE KEY UPDATE name = VALUES(name), price = VALUES(price), description = VALUES(description), category = VALUES(category), image = VALUES(image), featured = VALUES(featured);
