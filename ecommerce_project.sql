create database project_ecommerce;
use project_ecommerce;
-- create user table
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    phone VARCHAR(15),
    role VARCHAR(20),
    created_at DATETIME
);
-- create categories  table 
CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(100),
    description TEXT
);
-- create products tabel
CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    category_id INT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0,
    image_url VARCHAR(500),
    status ENUM('pending',
        'confirmed',
        'shipped',
        'delivered',
        'cancelled'
    ) DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);
-- create cart tabel
CREATE TABLE cart (
	cart_id INT primary key AUTO_INCREMENT,
    user_id INT,
    created_at datetime,
    
    foreign key (user_id) references users(user_id)
);

-- create cart_item table
CREATE TABLE cart_items (
    cart_item_id INT PRIMARY KEY AUTO_INCREMENT,
    cart_id INT,
    product_id INT,
    quantity INT NOT NULL,

    FOREIGN KEY (cart_id) REFERENCES cart(cart_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- create orders table
create table orders (
	order_id INT primary key AUTO_INCREMENT,
    user_id INT,
    total_amount DECIMAL(10,2) not null,
    status varchar(50),
    shipping_address TEXT,
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    foreign key (user_id) REFERENCES users(user_id)
);

-- create table order_items
CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    product_id INT,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- create table reviews
CREATE TABLE reviews (
    review_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    product_id INT,
    rating INT,
    comment TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- insert data 
INSERT INTO users
(user_id, name, email, password, phone, role, created_at)
VALUES
(1, 'Aarav Sharma', 'aarav.sharma@gmail.com', 'aarav123', '9876543210', 'customer', '2026-01-05 09:15:00'),
(2, 'Priya Reddy', 'priya.reddy@gmail.com', 'priya123', '9876543211', 'customer', '2026-01-08 11:30:00'),
(3, 'Rahul Kumar', 'rahul.kumar@gmail.com', 'rahul123', '9876543212', 'customer', '2026-01-12 14:20:00'),
(4, 'Sneha Iyer', 'sneha.iyer@gmail.com', 'sneha123', '9876543213', 'customer', '2026-01-15 10:45:00'),
(5, 'Vikram Singh', 'vikram.singh@gmail.com', 'vikram123', '9876543214', 'customer', '2026-01-18 16:00:00'),
(6, 'Ananya Das', 'ananya.das@gmail.com', 'ananya123', '9876543215', 'customer', '2026-01-20 12:10:00'),
(7, 'Karthik Raj', 'karthik.raj@gmail.com', 'karthik123', '9876543216', 'customer', '2026-01-22 09:40:00'),
(8, 'Meera Nair', 'meera.nair@gmail.com', 'meera123', '9876543217', 'customer', '2026-01-25 15:25:00'),
(9, 'Arjun Patel', 'arjun.patel@gmail.com', 'arjun123', '9876543218', 'customer', '2026-01-28 13:50:00'),
(10, 'Kavya Menon', 'kavya.menon@gmail.com', 'kavya123', '9876543219', 'customer', '2026-02-01 17:05:00');


INSERT INTO categories
(category_id, category_name, description)
VALUES
(1, 'Electronics', 'Electronic gadgets and accessories'),
(2, 'Laptops', 'Laptops for work, study and personal use'),
(3, 'Mobile Phones', 'Smartphones and mobile devices'),
(4, 'Clothing', 'Fashion and everyday clothing'),
(5, 'Footwear', 'Shoes and footwear for daily use'),
(6, 'Books', 'Educational and entertainment books'),
(7, 'Home Appliances', 'Useful appliances for home and kitchen'),
(8, 'Furniture', 'Furniture for home and office'),
(9, 'Beauty and Personal Care', 'Skincare and personal care products'),
(10, 'Sports and Fitness', 'Fitness and sports equipment');

INSERT INTO products
(category_id, name, description, price, stock, image_url, status)
VALUES

(1, 'boAt Rockerz 450 Headphones',
 'Wireless Bluetooth headphones with powerful bass',
 1499.00, 45, 'boat-rockerz-450.jpg', 'confirmed'),

(2, 'HP 15s Laptop',
 '15.6 inch laptop with 8GB RAM and 512GB SSD',
 52999.00, 12, 'hp-15s-laptop.jpg', 'pending'),

(3, 'Samsung Galaxy A55',
 '5G smartphone with AMOLED display and 128GB storage',
 38999.00, 20, 'samsung-galaxy-a55.jpg', 'confirmed'),

(4, 'Levis Mens Cotton T-Shirt',
 'Comfortable regular fit cotton t-shirt',
 999.00, 75, 'levis-tshirt.jpg', 'delivered'),

(5, 'Adidas Running Shoes',
 'Lightweight running shoes for everyday workouts',
 3499.00, 30, 'adidas-running-shoes.jpg', 'shipped'),

(6, 'Python Crash Course',
 'Beginner friendly book for learning Python programming',
 899.00, 18, 'python-crash-course.jpg', 'pending'),

(7, 'Philips Mixer Grinder',
 '750W mixer grinder with three stainless steel jars',
 4299.00, 15, 'philips-mixer.jpg', 'confirmed'),

(8, 'Ergonomic Office Chair',
 'Adjustable office chair with lumbar support',
 7499.00, 8, 'office-chair.jpg', 'shipped'),

(9, 'Lakme Face Cream',
 'Moisturizing face cream suitable for daily skincare',
 599.00, 40, 'lakme-face-cream.jpg', 'delivered'),

(10, 'Yoga Mat',
 'Non-slip exercise mat suitable for yoga and fitness',
 799.00, 50, 'yoga-mat.jpg', 'cancelled');


INSERT INTO cart
(user_id, created_at)
VALUES
(1, '2026-02-02 10:15:00'),
(2, '2026-02-03 12:30:00'),
(3, '2026-02-04 09:45:00'),
(4, '2026-02-05 14:20:00'),
(5, '2026-02-06 16:10:00'),
(6, '2026-02-07 11:35:00'),
(7, '2026-02-08 13:50:00'),
(8, '2026-02-09 10:05:00'),
(9, '2026-02-10 15:40:00'),
(10, '2026-02-11 17:15:00');

INSERT INTO cart_items
(cart_id, product_id, quantity)
VALUES
(1, 1, 1),
(1, 6, 1),
(2, 5, 1),
(3, 9, 2),
(4, 4, 2),
(5, 2, 1),
(6, 10, 1),
(7, 7, 1),
(8, 8, 1),
(9, 3, 1),
(10, 1, 2);

INSERT INTO orders
(user_id, total_amount, status, shipping_address, order_date)
VALUES
(1, 1499.00, 'pending', '12 Anna Nagar, Chennai, Tamil Nadu', '2026-02-15 09:10:00'),

(2, 52999.00, 'shipped', '45 Banjara Hills, Hyderabad, Telangana', '2026-02-15 11:25:00'),

(3, 3499.00, 'delivered', '18 Indiranagar, Bengaluru, Karnataka', '2026-02-16 13:40:00'),

(4, 999.00, 'confirmed', '22 Adyar, Chennai, Tamil Nadu', '2026-02-16 15:20:00'),

(5, 649.00, 'cancelled', '10 Velachery, Chennai, Tamil Nadu', '2026-02-17 10:15:00'),

(6, 4299.00, 'delivered', '8 Park Street, Kolkata, West Bengal', '2026-02-17 12:30:00'),

(7, 7499.00, 'pending', '35 T Nagar, Chennai, Tamil Nadu', '2026-02-18 14:10:00'),

(8, 799.00, 'confirmed', '14 Kakkanad, Kochi, Kerala', '2026-02-18 16:45:00'),

(9, 38999.00, 'shipped', '27 Andheri West, Mumbai, Maharashtra', '2026-02-19 09:35:00'),

(10, 1598.00, 'cancelled', '19 Vasant Kunj, New Delhi, Delhi', '2026-02-19 11:50:00');


INSERT INTO order_items
(order_id, product_id, quantity, price)
VALUES
(1, 1, 1, 1499.00),
(1, 6, 1, 899.00),

(2, 5, 1, 3499.00),

(3, 9, 2, 649.00),

(4, 4, 2, 999.00),

(5, 2, 1, 52999.00),

(6, 6, 1, 899.00),

(7, 7, 1, 4299.00),

(8, 8, 1, 7499.00),

(9, 3, 1, 38999.00),

(10, 10, 2, 799.00);


INSERT INTO reviews
(user_id, product_id, rating, comment, created_at)
VALUES
(1, 1, 5, 'The sound quality is really good and the battery lasts for a long time.', '2026-02-05 18:30:00'),

(2, 5, 4, 'Comfortable for running and the size fits well.', '2026-02-06 11:15:00'),

(3, 9, 5, 'Very gentle on the skin. I have been using it daily.', '2026-02-07 09:45:00'),

(4, 4, 4, 'Good quality material and comfortable to wear.', '2026-02-08 14:20:00'),

(5, 2, 5, 'The laptop is fast and works well for office work and coding.', '2026-02-09 16:40:00'),

(6, 6, 5, 'A very helpful book for beginners learning Python.', '2026-02-10 10:30:00'),

(7, 7, 4, 'Works well and the jars are good quality.', '2026-02-11 13:25:00'),

(8, 8, 5, 'Very comfortable chair for long working hours.', '2026-02-12 15:10:00'),

(9, 3, 4, 'The display is excellent and the phone performance is smooth.', '2026-02-13 12:45:00'),

(10, 10, 5, 'Good grip and comfortable thickness for yoga exercises.', '2026-02-14 17:00:00');

CREATE TABLE analytics_orders (
    order_id INT,
    user_id INT,
    total_amount DECIMAL(10,2),
    status VARCHAR(50),
    shipping_address TEXT,
    order_date DATETIME,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    order_item_id INT,
    product_id INT,
    quantity INT,
    price_order_item DECIMAL(10,2),
    category_id INT,
    product_name VARCHAR(255),
    price_product DECIMAL(10,2),
    category VARCHAR(100),
    line_total DECIMAL(10,2)
);

SELECT *
FROM analytics_orders;

SELECT COUNT(*) AS total_rows
FROM analytics_orders;

SELECT
    order_id,
    product_name,
    quantity,
    price_order_item,
    line_total
FROM analytics_orders;

select * from analytics_orders;
