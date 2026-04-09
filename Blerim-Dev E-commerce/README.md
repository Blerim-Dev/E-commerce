# 🛒 E-Commerce Console Application (Python)

This project is a simple **console-based e-commerce application** built with Python. It simulates the core functionalities of an online store, including product management, customers, shopping cart, and orders.

---

## 🚀 Features

* 👤 User registration and login
* 📦 Product management (stored in files)
* 🔍 Search products by name
* 🛒 Add products to shopping cart
* 💳 Checkout and order creation
* 📜 View order history
* 💾 Data persistence using `.txt` files

---

## 🧱 Project Structure

The project is organized using object-oriented programming principles with the following main classes:

* `Product` – represents a product
* `Person` – base class for people
* `Customer` – inherits from Person
* `OrderItem` – represents a product inside an order
* `Order` – represents a customer order
* `ShoppingCart` – manages the shopping cart

---

## 🛠️ Technologies Used

* Python 3
* File handling (`.txt`)
* Object-Oriented Programming (OOP)

---

## 📂 Data Files

The application uses text files for data persistence. These files are **automatically created at runtime** if they do not exist:

- `products.txt` – stores product data  
- `customers.txt` – stores customer information  
- `orders.txt` – stores order history  

### 🔄 Auto Initialization
- If `products.txt` does not exist, it is automatically created with default products.
- Other files (`customers.txt`, `orders.txt`) are created when data is first saved.

---

## ▶️ How to Run

1. Make sure you have Python 3 installed
2. Save the code in a file, for example:

   ```bash
   ecommerce.py
   ```
3. Run the program:

   ```bash
   python ecommerce.py
   ```

---

## 📋 Application Menu

When running the app, you will see the following options:

1. Login
2. Create new account
3. View all products
4. Search product by name
5. Add product to cart
6. Checkout
7. View my orders
8. Exit

---

## 🔄 How It Works

* Users can register or log in
* Browse and search for products
* Add items to the shopping cart
* During checkout:

  * Stock availability is validated
  * Product quantities are updated
  * A new order is created
* All data is saved into text files

---

## ⚠️ Validations Included

* Email must contain `@`
* Name cannot be empty
* Quantity must be greater than 0
* Stock is checked before purchase

---

## 📌 Possible Improvements

* Add a GUI (Tkinter or Web App)
* Use a database (SQLite / MySQL)
* Implement advanced authentication
* Simulate online payments
* Admin panel for managing products

---

## 👨‍💻 Author

Developed as a learning project for practicing Python and Object-Oriented Programming.

---

## 📄 License

This project is open-source and intended for educational purposes.
