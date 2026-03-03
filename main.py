

from abc import ABC, abstractmethod
from datetime import datetime
import random


# ===================== ABSTRACTION - BASE CLASSES =====================

class Discountable(ABC):
    """Abstract class for items that can have discounts"""

    @abstractmethod
    def apply_discount(self, discount_percent):
        """Each product can apply discount differently"""
        pass


class Payment(ABC):
    """Abstract Payment class - Polymorphism implementation"""

    def __init__(self, amount):
        self._amount = amount
        self._status = "Pending"
        self._transaction_id = None

    @abstractmethod
    def process_payment(self):
        """Each payment method will implement its own processing"""
        pass

    def get_status(self):
        return self._status

    def get_transaction_id(self):
        return self._transaction_id


# ===================== PRODUCT CLASSES - INHERITANCE & POLYMORPHISM =====================

class Product(Discountable):
    """Base Product class demonstrating Encapsulation"""

    def __init__(self, product_id, name, price, stock):
        self.__product_id = product_id  # Private attribute
        self.__name = name  # Private attribute
        self.__price = price  # Private attribute
        self.__stock = stock  # Private attribute

    # Getters - Encapsulation
    def get_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_stock(self):
        return self.__stock

    # Setters
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")

    def update_stock(self, quantity):
        """Update stock quantity"""
        if self.__stock + quantity >= 0:
            self.__stock += quantity
            return True
        return False

    # Polymorphism - This method will be overridden in derived classes
    def apply_discount(self, discount_percent):
        """Default discount implementation"""
        if 0 <= discount_percent <= 100:
            discount_amount = self.__price * (discount_percent / 100)
            self.__price -= discount_amount
            return f"{discount_percent}% discount applied! New price: Rs.{self.__price:.2f}"
        return "Invalid discount percentage!"

    def display_info(self):
        """Display product details"""
        return f"""
Product ID: {self.__product_id}
Name: {self.__name}
Price: Rs.{self.__price:.2f}
Stock: {self.__stock} units
"""


class Electronics(Product):
    """Electronics products - Inheritance example"""

    def __init__(self, product_id, name, price, stock, warranty_years, brand):
        super().__init__(product_id, name, price, stock)
        self.warranty_years = warranty_years
        self.brand = brand

    # Polymorphism - Overriding parent method
    def apply_discount(self, discount_percent):
        """Electronics have special discount logic"""
        if discount_percent > 20:
            print("Maximum 20% discount allowed on Electronics!")
            discount_percent = 20
        return super().apply_discount(discount_percent)

    def display_info(self):
        """Override to add extra info"""
        base_info = super().display_info()
        return base_info + f"""Brand: {self.brand}
Warranty: {self.warranty_years} years
Category: Electronics
"""


class Clothing(Product):
    """Clothing products"""

    def __init__(self, product_id, name, price, stock, size, material):
        super().__init__(product_id, name, price, stock)
        self.size = size
        self.material = material

    # Polymorphism - Different discount strategy
    def apply_discount(self, discount_percent):
        """Clothing can have seasonal discounts"""
        if discount_percent > 50:
            print("Maximum 50% discount allowed!")
            discount_percent = 50
        return super().apply_discount(discount_percent)

    def display_info(self):
        base_info = super().display_info()
        return base_info + f"""Size: {self.size}
Material: {self.material}
Category: Clothing
"""


class Books(Product):
    """Books category"""

    def __init__(self, product_id, name, price, stock, author, isbn):
        super().__init__(product_id, name, price, stock)
        self.author = author
        self.isbn = isbn

    def apply_discount(self, discount_percent):
        """Books have fixed discount limits"""
        if discount_percent > 15:
            print("Books maximum 15% discount!")
            discount_percent = 15
        return super().apply_discount(discount_percent)

    def display_info(self):
        base_info = super().display_info()
        return base_info + f"""Author: {self.author}
ISBN: {self.isbn}
Category: Books
"""


# ===================== USER MANAGEMENT - ENCAPSULATION & INHERITANCE =====================

class User:
    """Base User class demonstrating Encapsulation"""

    def __init__(self, user_id, name, email, password):
        self.__user_id = user_id  # Private
        self.__name = name  # Private
        self.__email = email  # Private
        self.__password = password  # Private - for security
        self.__created_at = datetime.now()

    # Getters
    def get_id(self):
        return self.__user_id

    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def verify_password(self, password):
        """Verify password - Security"""
        return self.__password == password

    def change_password(self, old_password, new_password):
        """Change password"""
        if self.verify_password(old_password):
            self.__password = new_password
            return "Password changed successfully!"
        return "Old password incorrect!"

    def display_info(self):
        return f"""
User ID: {self.__user_id}
Name: {self.__name}
Email: {self.__email}
Member since: {self.__created_at.strftime('%d-%m-%Y')}
"""


class Customer(User):
    """Customer class - Inherits from User"""

    def __init__(self, user_id, name, email, password, phone, address):
        super().__init__(user_id, name, email, password)
        self.phone = phone
        self.address = address
        self.__order_history = []  # Private - Order history
        self.__wishlist = []  # Private - Wishlist
        self.__loyalty_points = 0  # Private - Loyalty points

    # Wishlist operations
    def add_to_wishlist(self, product):
        """Add product to wishlist"""
        if product not in self.__wishlist:
            self.__wishlist.append(product)
            return f"{product.get_name()} added to wishlist!"
        return "Already in wishlist!"

    def get_wishlist(self):
        """Return wishlist"""
        return self.__wishlist.copy()

    # Order history
    def add_order(self, order):
        """Add order to history"""
        self.__order_history.append(order)
        self.__loyalty_points += int(order.get_total() / 100)

    def get_order_history(self):
        """Return order history"""
        return self.__order_history.copy()

    def get_loyalty_points(self):
        """Check loyalty points"""
        return self.__loyalty_points

    def use_loyalty_points(self, points):
        """Use loyalty points for discount"""
        if points <= self.__loyalty_points:
            self.__loyalty_points -= points
            return points * 10  # 1 point = Rs.10 discount
        return 0

    def display_info(self):
        """Override - with extra customer info"""
        base_info = super().display_info()
        return base_info + f"""Phone: {self.phone}
Address: {self.address}
Loyalty Points: {self.__loyalty_points}
Total Orders: {len(self.__order_history)}
Wishlist Items: {len(self.__wishlist)}
"""


# ===================== SHOPPING CART - ENCAPSULATION =====================

class CartItem:
    """Individual cart item - Product + Quantity"""

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def get_subtotal(self):
        """Item total price"""
        return self.product.get_price() * self.quantity

    def __str__(self):
        return f"{self.product.get_name()} x {self.quantity} = Rs.{self.get_subtotal():.2f}"


class ShoppingCart:
    """Shopping Cart class - Strong Encapsulation example"""

    def __init__(self):
        self.__items = []  # Private - Cart items
        self.__discount_code = None
        self.__discount_percent = 0

    def add_item(self, product, quantity=1):
        """Add item to cart"""
        if product.get_stock() < quantity:
            return f"Only {product.get_stock()} units available!"

        # Check if product already in cart
        for item in self.__items:
            if item.product.get_id() == product.get_id():
                if product.get_stock() >= item.quantity + quantity:
                    item.quantity += quantity
                    return f"Updated {product.get_name()} quantity to {item.quantity}"
                else:
                    return f"Cannot add more. Only {product.get_stock()} available!"

        # Add new item
        cart_item = CartItem(product, quantity)
        self.__items.append(cart_item)
        return f"{product.get_name()} added to cart!"

    def remove_item(self, product_id):
        """Remove item from cart"""
        for item in self.__items:
            if item.product.get_id() == product_id:
                self.__items.remove(item)
                return "Item removed from cart!"
        return "Item not found in cart!"

    def update_quantity(self, product_id, new_quantity):
        """Update quantity"""
        if new_quantity <= 0:
            return self.remove_item(product_id)

        for item in self.__items:
            if item.product.get_id() == product_id:
                if item.product.get_stock() >= new_quantity:
                    item.quantity = new_quantity
                    return f"Quantity updated to {new_quantity}"
                else:
                    return f"Only {item.product.get_stock()} units available!"
        return "Item not found in cart!"

    def apply_discount_code(self, code):
        """Apply discount code"""
        discount_codes = {
            "WELCOME10": 10,
            "SAVE20": 20,
            "FESTIVE30": 30,
            "VIP50": 50
        }

        if code in discount_codes:
            self.__discount_code = code
            self.__discount_percent = discount_codes[code]
            return f"Discount code '{code}' applied! {self.__discount_percent}% off"
        return "Invalid discount code!"

    def get_subtotal(self):
        """Cart subtotal (without discount)"""
        total = 0
        for item in self.__items:
            total += item.get_subtotal()
        return total

    def get_discount_amount(self):
        """Calculate discount amount"""
        subtotal = self.get_subtotal()
        return subtotal * (self.__discount_percent / 100)

    def get_total(self):
        """Final total (with discount)"""
        return self.get_subtotal() - self.get_discount_amount()

    def get_items(self):
        """Return cart items (copy)"""
        return self.__items.copy()

    def get_item_count(self):
        """Total items count"""
        return len(self.__items)

    def is_empty(self):
        """Check if cart is empty"""
        return len(self.__items) == 0

    def clear_cart(self):
        """Clear cart"""
        self.__items = []
        self.__discount_code = None
        self.__discount_percent = 0

    def display_cart(self):
        """Display cart"""
        if self.is_empty():
            return "Your cart is empty!"

        result = "\n" + "=" * 50 + "\n"
        result += "SHOPPING CART\n"
        result += "=" * 50 + "\n\n"

        for i, item in enumerate(self.__items, 1):
            result += f"{i}. {item}\n"

        result += "\n" + "-" * 50 + "\n"
        result += f"Subtotal: Rs.{self.get_subtotal():.2f}\n"

        if self.__discount_percent > 0:
            result += f"Discount ({self.__discount_code} - {self.__discount_percent}%): -Rs.{self.get_discount_amount():.2f}\n"

        result += f"{'=' * 50}\n"
        result += f"TOTAL: Rs.{self.get_total():.2f}\n"
        result += f"{'=' * 50}\n"

        return result


# ===================== PAYMENT METHODS - POLYMORPHISM =====================

class CashOnDelivery(Payment):
    """COD Payment - Polymorphism example"""

    def process_payment(self):
        """COD processing"""
        self._status = "Confirmed"
        self._transaction_id = f"COD{random.randint(100000, 999999)}"
        return f"""
Cash on Delivery Confirmed!
Amount to pay: Rs.{self._amount:.2f}
Transaction ID: {self._transaction_id}
Pay at the time of delivery
"""


class CardPayment(Payment):
    """Card Payment"""

    def __init__(self, amount, card_number, cvv):
        super().__init__(amount)
        self.__card_number = card_number[-4:]  # Last 4 digits only
        self.__cvv = cvv  # Private

    def process_payment(self):
        """Card payment processing simulation"""
        if len(str(self.__cvv)) == 3:
            self._status = "Success"
            self._transaction_id = f"CARD{random.randint(100000, 999999)}"
            return f"""
Card Payment Successful!
Card: ****{self.__card_number}
Amount: Rs.{self._amount:.2f}
Transaction ID: {self._transaction_id}
"""
        else:
            self._status = "Failed"
            return "Invalid CVV!"


class UPIPayment(Payment):
    """UPI Payment"""

    def __init__(self, amount, upi_id):
        super().__init__(amount)
        self.__upi_id = upi_id

    def process_payment(self):
        """UPI payment processing"""
        if "@" in self.__upi_id:
            self._status = "Success"
            self._transaction_id = f"UPI{random.randint(100000, 999999)}"
            return f"""
UPI Payment Successful!
UPI ID: {self.__upi_id}
Amount: Rs.{self._amount:.2f}
Transaction ID: {self._transaction_id}
"""
        else:
            self._status = "Failed"
            return "Invalid UPI ID!"


class NetBanking(Payment):
    """Net Banking Payment"""

    def __init__(self, amount, bank_name, account_number):
        super().__init__(amount)
        self.__bank_name = bank_name
        self.__account_number = account_number[-4:]

    def process_payment(self):
        """Net banking processing"""
        self._status = "Success"
        self._transaction_id = f"NB{random.randint(100000, 999999)}"
        return f"""
Net Banking Payment Successful!
Bank: {self.__bank_name}
Account: ****{self.__account_number}
Amount: Rs.{self._amount:.2f}
Transaction ID: {self._transaction_id}
"""


# ===================== ORDER CLASS =====================

class Order:
    """Order class - Encapsulation example"""

    order_counter = 1000  # Class variable

    def __init__(self, customer, cart_items, payment_method):
        self.__order_id = Order.order_counter
        Order.order_counter += 1

        self.__customer = customer
        self.__items = cart_items.copy()
        self.__payment_method = payment_method
        self.__order_date = datetime.now()
        self.__status = "Processing"
        self.__total = 0

        # Calculate total
        for item in self.__items:
            self.__total += item.get_subtotal()

    def get_order_id(self):
        return self.__order_id

    def get_total(self):
        return self.__total

    def get_status(self):
        return self.__status

    def update_status(self, new_status):
        """Update order status"""
        valid_statuses = ["Processing", "Confirmed", "Shipped", "Delivered", "Cancelled"]
        if new_status in valid_statuses:
            self.__status = new_status
            return f"Order status updated to: {new_status}"
        return "Invalid status!"

    def process_order(self):
        """Process the order"""
        payment_result = self.__payment_method.process_payment()

        if self.__payment_method.get_status() in ["Success", "Confirmed"]:
            self.__status = "Confirmed"

            # Update stock
            for item in self.__items:
                item.product.update_stock(-item.quantity)

            return True, payment_result
        else:
            self.__status = "Failed"
            return False, payment_result

    def display_order(self):
        """Display order details"""
        result = "\n" + "=" * 60 + "\n"
        result += f"ORDER DETAILS - #{self.__order_id}\n"
        result += "=" * 60 + "\n\n"
        result += f"Customer: {self.__customer.get_name()}\n"
        result += f"Order Date: {self.__order_date.strftime('%d-%m-%Y %H:%M')}\n"
        result += f"Status: {self.__status}\n\n"
        result += "Items:\n"
        result += "-" * 60 + "\n"

        for i, item in enumerate(self.__items, 1):
            result += f"{i}. {item}\n"

        result += "-" * 60 + "\n"
        result += f"Total Amount: Rs.{self.__total:.2f}\n"
        result += f"Payment: {type(self.__payment_method).__name__}\n"
        result += f"Transaction: {self.__payment_method.get_transaction_id()}\n"
        result += "=" * 60 + "\n"

        return result


# ===================== MAIN APPLICATION =====================

class EcommerceStore:
    """Main Store class - Manages everything"""

    def __init__(self):
        self.products = []
        self.customers = []
        self.current_customer = None
        self.cart = None
        self.orders = []

        self.initialize_products()

    def initialize_products(self):
        """Add sample products"""
        # Electronics
        self.products.append(
            Electronics("E001", "Samsung Galaxy S23", 75000, 10, 1, "Samsung")
        )
        self.products.append(
            Electronics("E002", "MacBook Air M2", 115000, 5, 1, "Apple")
        )
        self.products.append(
            Electronics("E003", "Sony WH-1000XM5", 29990, 15, 2, "Sony")
        )

        # Clothing
        self.products.append(
            Clothing("C001", "Levi's Jeans", 2999, 20, "32", "Denim")
        )
        self.products.append(
            Clothing("C002", "Nike T-Shirt", 1499, 30, "L", "Cotton")
        )
        self.products.append(
            Clothing("C003", "Adidas Hoodie", 3499, 15, "M", "Polyester")
        )

        # Books
        self.products.append(
            Books("B001", "Atomic Habits", 599, 50, "James Clear", "978-0735211292")
        )
        self.products.append(
            Books("B002", "Rich Dad Poor Dad", 399, 40, "Robert Kiyosaki", "978-1612680194")
        )
        self.products.append(
            Books("B003", "Python Crash Course", 899, 25, "Eric Matthes", "978-1593279288")
        )

    def register_customer(self):
        """Register new customer"""
        print("\n" + "=" * 50)
        print("CUSTOMER REGISTRATION")
        print("=" * 50)

        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")
        phone = input("Enter phone: ")
        address = input("Enter address: ")

        customer_id = f"CUST{len(self.customers) + 1001}"
        customer = Customer(customer_id, name, email, password, phone, address)
        self.customers.append(customer)

        print(f"\nRegistration successful! Your ID: {customer_id}")
        return customer

    def login(self):
        """Customer login"""
        print("\n" + "=" * 50)
        print("LOGIN")
        print("=" * 50)

        email = input("Enter email: ")
        password = input("Enter password: ")

        for customer in self.customers:
            if customer.get_email() == email and customer.verify_password(password):
                self.current_customer = customer
                self.cart = ShoppingCart()
                print(f"\nWelcome back, {customer.get_name()}!")
                return True

        print("\nInvalid credentials!")
        return False

    def display_products(self):
        """Display all products"""
        print("\n" + "=" * 60)
        print("AVAILABLE PRODUCTS")
        print("=" * 60)

        for i, product in enumerate(self.products, 1):
            print(f"\n{i}.")
            print(product.display_info())

    def search_product(self):
        """Search product"""
        query = input("\nEnter product name or ID: ").lower()

        results = []
        for product in self.products:
            if (query in product.get_name().lower() or
                    query == product.get_id().lower()):
                results.append(product)

        if results:
            print(f"\nFound {len(results)} product(s):")
            for product in results:
                print(product.display_info())
            return results
        else:
            print("\nNo products found!")
            return []

    def add_to_cart_menu(self):
        """Add product to cart"""
        self.display_products()

        try:
            choice = int(input("\nEnter product number to add: "))
            if 1 <= choice <= len(self.products):
                product = self.products[choice - 1]
                quantity = int(input("Enter quantity: "))

                result = self.cart.add_item(product, quantity)
                print(f"\n{result}")
            else:
                print("\nInvalid choice!")
        except ValueError:
            print("\nPlease enter a valid number!")

    def view_cart(self):
        """View cart"""
        print(self.cart.display_cart())

    def apply_discount(self):
        """Apply discount code"""
        print("\nAvailable Discount Codes:")
        print("WELCOME10 - 10% off")
        print("SAVE20 - 20% off")
        print("FESTIVE30 - 30% off")
        print("VIP50 - 50% off (VIP only)")

        code = input("\nEnter discount code: ").upper()
        result = self.cart.apply_discount_code(code)
        print(f"\n{result}")

    def checkout(self):
        """Checkout process"""
        if self.cart.is_empty():
            print("\nYour cart is empty!")
            return

        print(self.cart.display_cart())

        print("\nSELECT PAYMENT METHOD")
        print("=" * 50)
        print("1. Cash on Delivery (COD)")
        print("2. Credit/Debit Card")
        print("3. UPI")
        print("4. Net Banking")

        try:
            payment_choice = int(input("\nEnter choice: "))
            total_amount = self.cart.get_total()
            payment_method = None

            if payment_choice == 1:
                payment_method = CashOnDelivery(total_amount)

            elif payment_choice == 2:
                card_number = input("Enter card number: ")
                cvv = input("Enter CVV: ")
                payment_method = CardPayment(total_amount, card_number, cvv)

            elif payment_choice == 3:
                upi_id = input("Enter UPI ID: ")
                payment_method = UPIPayment(total_amount, upi_id)

            elif payment_choice == 4:
                bank = input("Enter bank name: ")
                account = input("Enter account number: ")
                payment_method = NetBanking(total_amount, bank, account)

            else:
                print("\nInvalid payment method!")
                return

            order = Order(self.current_customer, self.cart.get_items(), payment_method)

            success, message = order.process_order()
            print(message)

            if success:
                self.orders.append(order)
                self.current_customer.add_order(order)

                print(order.display_order())

                self.cart.clear_cart()

                print("\nThank you for your order!")
            else:
                print("\nOrder failed! Please try again.")

        except ValueError:
            print("\nInvalid input!")

    def view_orders(self):
        """View order history"""
        orders = self.current_customer.get_order_history()

        if not orders:
            print("\nNo orders yet!")
            return

        print(f"\nYou have {len(orders)} order(s):")
        for order in orders:
            print(order.display_order())

    def customer_menu(self):
        """Customer menu"""
        while True:
            print("\n" + "=" * 60)
            print(f"Hello, {self.current_customer.get_name()}!")
            print("=" * 60)
            print("1. Browse Products")
            print("2. Search Products")
            print("3. Add to Cart")
            print("4. View Cart")
            print("5. Apply Discount Code")
            print("6. Checkout")
            print("7. My Orders")
            print("8. My Profile")
            print("9. Logout")
            print("=" * 60)

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.display_products()
                elif choice == 2:
                    self.search_product()
                elif choice == 3:
                    self.add_to_cart_menu()
                elif choice == 4:
                    self.view_cart()
                elif choice == 5:
                    self.apply_discount()
                elif choice == 6:
                    self.checkout()
                elif choice == 7:
                    self.view_orders()
                elif choice == 8:
                    print(self.current_customer.display_info())
                elif choice == 9:
                    print("\nLogging out...")
                    self.current_customer = None
                    self.cart = None
                    break
                else:
                    print("\nInvalid choice!")

            except ValueError:
                print("\nPlease enter a valid number!")

            input("\nPress Enter to continue...")

    def run(self):
        """Run main application"""
        print("\n" + "=" * 60)
        print("WELCOME TO E-COMMERCE STORE")
        print("=" * 60)

        while True:
            print("\n1. Register")
            print("2. Login")
            print("3. Exit")

            try:
                choice = int(input("\nEnter your choice: "))

                if choice == 1:
                    self.register_customer()
                elif choice == 2:
                    if self.login():
                        self.customer_menu()
                elif choice == 3:
                    print("\nThank you for visiting! Goodbye!")
                    break
                else:
                    print("\nInvalid choice!")

            except ValueError:
                print("\nPlease enter a valid number!")


# ===================== PROGRAM START =====================

if __name__ == "__main__":

    store = EcommerceStore()
    store.run()
