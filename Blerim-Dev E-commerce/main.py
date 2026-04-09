import os
import datetime


class Product:
    def __init__(self, product_id, name, description, price, stock_quantity):
        self.product_id = product_id
        self.name = name
        self.description = description
        self.price = price
        self.stock_quantity = stock_quantity

    def __str__(self):
        return f"[{self.product_id}] {self.name} | {self.price}€ | Stok: {self.stock_quantity}"


class Person:
    def __init__(self, name, email):
        if not name.strip():
            raise ValueError("Emri nuk mund të jetë bosh.")
        if "@" not in email:
            raise ValueError("Email nuk është i saktë.")
        self.name = name
        self.email = email

    def get_name(self):
        return self.name

    def set_name(self, name):
        if not name.strip(): raise ValueError("Emri nuk mund të jetë bosh.")
        self.name = name

    def get_email(self):
        return self.email

    def set_email(self, email):
        if "@" not in email: raise ValueError("Email nuk është i saktë.")
        self.email = email


class Customer(Person):
    def __init__(self, customer_id, name, email, phone_number):
        super().__init__(name, email)
        if customer_id <= 0:
            raise ValueError("ID e klientit duhet të jetë numër pozitiv.")
        self.customer_id = customer_id
        if not phone_number.strip():
            raise ValueError("Numri i telefonit nuk mund të jetë bosh.")
        self.phone_number = phone_number

    def __str__(self):
        return f"[{self.customer_id}] {self.name} | {self.email} | {self.phone_number}"

    def get_customer_id(self):
        return self.customer_id

    def set_customer_id(self, customer_id):
        if customer_id <= 0: raise ValueError("ID e klientit duhet të jetë numër pozitiv.")
        self.customer_id = customer_id

    def get_phone_number(self):
        return self.phone_number

    def set_phone_number(self, phone_number):
        if not phone_number.strip(): raise ValueError("Numri i telefonit nuk mund të jetë bosh.")
        self.phone_number = phone_number


class OrderItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def get_total(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity} = {self.get_total()}€"


class Order:
    def __init__(self, order_id, customer, order_items, order_date=None):
        self.order_id = order_id
        self.customer = customer
        self.order_items = order_items
        self.order_date = order_date if order_date else datetime.datetime.now()

    def get_total(self):
        return sum(item.get_total() for item in self.order_items)

    def __str__(self):
        items_str = "\n".join(str(item) for item in self.order_items)
        return f"Porosia #{self.order_id} | {self.order_date.strftime('%Y-%m-%d %H:%M:%S')}\n{items_str}\nTOTAL: {self.get_total()}€"


class ShoppingCart:
    def __init__(self, customer):
        self.customer = customer
        self.order_items = []

    def add_item(self, product, quantity):
        if quantity <= 0:
            print("Sasia duhet të jetë më e madhe se 0.")
            return
        for item in self.order_items:
            if item.product.product_id == product.product_id:
                if item.quantity + quantity > product.stock_quantity:
                    print("Nuk ka stok të mjaftueshëm!")
                    return
                item.quantity += quantity
                return
        self.order_items.append(OrderItem(product, quantity))

    def calculate_total(self):
        return sum(item.get_total() for item in self.order_items)

    def clear_cart(self):
        self.order_items.clear()

    def is_empty(self):
        return len(self.order_items) == 0

    def __str__(self):
        if self.is_empty(): return "Shporta është bosh!"
        return "\n".join(str(item) for item in self.order_items) + f"\nTOTAL: {self.calculate_total()}€"


def load_customers():
    customers = []
    if os.path.exists("customers.txt"):
        with open("customers.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    cid, name, email, phone = line.split("|")
                    customers.append(Customer(int(cid), name, email, phone))
    return customers


def save_customers(customers):
    with open("customers.txt", "w", encoding="utf-8") as f:
        for c in customers:
            f.write(f"{c.customer_id}|{c.name}|{c.email}|{c.phone_number}\n")


def load_products():
    products = []
    if os.path.exists("products.txt"):
        with open("products.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    pid, name, desc, price, stock = line.split("|")
                    products.append(Product(int(pid), name, desc, float(price), int(stock)))
    else:
        products = [
            Product(1, "Laptop", "Laptop i shpejtë", 900, 5),
            Product(2, "Mouse", "Mouse wireless", 20, 50),
            Product(3, "Keyboard", "Keyboard mekanik", 45, 30),
            Product(4, "Monitor", "Monitor 24 inch", 150, 10),
            Product(5, "Headphones", "Headphones Bluetooth", 60, 15)
        ]
        save_products(products)
    return products


def save_products(products):
    with open("products.txt", "w", encoding="utf-8") as f:
        for p in products:
            f.write(f"{p.product_id}|{p.name}|{p.description}|{p.price}|{p.stock_quantity}\n")


def load_orders(products, customers):
    orders = []
    if os.path.exists("orders.txt"):
        with open("orders.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    order_id, customer_id, items_str, date_str = line.split("|")
                    customer = next((c for c in customers if c.customer_id == int(customer_id)), None)
                    order_items = []
                    for item in items_str.split(","):
                        pid, name, qty, price = item.split(":")
                        prod = next((p for p in products if p.product_id == int(pid)), None)
                        if not prod:
                            prod = Product(int(pid), name, "", float(price), 0)
                        order_items.append(OrderItem(prod, int(qty)))
                    orders.append(Order(int(order_id), customer, order_items,
                                        datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")))
    return orders


def save_orders(orders):
    with open("orders.txt", "w", encoding="utf-8") as f:
        for o in orders:
            items_str = ",".join(
                f"{item.product.product_id}:{item.product.name}:{item.quantity}:{item.product.price}" for item in
                o.order_items)
            f.write(f"{o.order_id}|{o.customer.customer_id}|{items_str}|{o.order_date.strftime('%Y-%m-%d %H:%M:%S')}\n")


def login_customer(customers):
    search = input("Shkruaj emrin ose email për login: ").strip()
    for c in customers:
        if c.name == search or c.email == search:
            print(f"Mirë se erdhe, {c.name}!")
            return c
    print("Nuk u gjet klienti.")
    return None


def create_customer(customers, next_customer_id):
    print("Krijo një account të ri:")
    name = input("Emri: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    new_customer = Customer(next_customer_id, name, email, phone)
    customers.append(new_customer)
    save_customers(customers)
    print(f"Account-i i ri u krijua me ID {next_customer_id}.")
    return new_customer


def view_products(products):
    if not products:
        print("Nuk ka produkte për momentin.")
    for p in products: print(p)


def search_products(products):
    name = input("Shkruaj emrin e produktit për kërkim: ").strip()
    found = [p for p in products if name.lower() in p.name.lower()]
    if not found:
        print("Nuk u gjet asnjë produkt me këtë emër.")
    else:
        for p in found: print(p)


def add_to_cart(cart, products):
    try:
        pid = int(input("Shkruaj ID e produktit: "))
        qty = int(input("Sasia: "))
    except ValueError:
        print("Vendos numra të vlefshëm!")
        return
    for p in products:
        if p.product_id == pid:
            if qty <= 0:
                print("Sasia duhet të jetë më e madhe se 0.")
                return
            if qty > p.stock_quantity:
                print("Stoku nuk mjafton!")
                return
            cart.add_item(p, qty)
            print(f"{qty}x {p.name} u shtua në shportë.")
            return
    print("Produkt i pa gjetur.")


def main():
    products = load_products()
    customers = load_customers()
    orders = load_orders(products, customers)
    next_customer_id = max([c.customer_id for c in customers], default=0) + 1
    next_order_id = max([o.order_id for o in orders], default=0) + 1
    active_customer = None
    cart = None

    while True:
        print("\n--- MENU ---")
        print("1. Login")
        print("2. Krijo account të ri")
        print("3. Shiko të gjitha produktet")
        print("4. Kërko produkt sipas emrit")
        print("5. Shto produkt në shportë")
        print("6. Checkout")
        print("7. Shiko porositë e mia")
        print("8. Exit")
        choice = input("Zgjidh opsionin: ").strip()

        if choice == "1":
            active_customer = login_customer(customers)
            if active_customer: cart = ShoppingCart(active_customer)

        elif choice == "2":
            active_customer = create_customer(customers, next_customer_id)
            next_customer_id += 1
            cart = ShoppingCart(active_customer)

        elif choice == "3":
            view_products(products)

        elif choice == "4":
            search_products(products)

        elif choice == "5":
            if not active_customer:
                print("Duhet të bësh login më parë.")
            else:
                add_to_cart(cart, products)

        elif choice == "6":
            if not active_customer:
                print("Duhet të bësh login më parë.")
            elif cart.is_empty():
                print("Shporta është bosh. Shto produkte.")
            else:
                for item in cart.order_items:
                    if item.quantity > item.product.stock_quantity:
                        print(f"Nuk ka stok të mjaftueshëm për {item.product.name}")
                        break
                else:
                    for item in cart.order_items:
                        item.product.stock_quantity -= item.quantity
                    new_order = Order(next_order_id, active_customer, cart.order_items.copy())
                    next_order_id += 1
                    orders.append(new_order)
                    save_orders(orders)
                    save_products(products)
                    cart.clear_cart()
                    print(f"Checkout kryer me sukses. Totali juaj është: {new_order.get_total()}€")

        elif choice == "7":
            if not active_customer:
                print("Duhet të bësh login më parë.")
            else:
                user_orders = [o for o in orders if o.customer.customer_id == active_customer.customer_id]
                if not user_orders:
                    print("Nuk ka porosi deri tani.")
                else:
                    print(f"Porositë e klientit {active_customer.name}:")
                    for o in user_orders:
                        print(o)
                        print("-" * 30)

        elif choice == "8":
            print("Mirupafshim!")
            break
        else:
            print("Opsion i pavlefshëm.")


if __name__ == "__main__":
    main()