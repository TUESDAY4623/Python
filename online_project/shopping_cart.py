import json
from typing import Dict, Optional
from abc import ABC, abstractmethod

class Product(ABC):
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int):
        self._product_id = product_id
        self._name = name
        self._price = price
        self._quantity_available = quantity_available

    @property
    def product_id(self) -> str:
        return self._product_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def price(self) -> float:
        return self._price

    @property
    def quantity_available(self) -> int:
        return self._quantity_available

    @quantity_available.setter
    def quantity_available(self, value: int) -> None:
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity_available = value

    def decrease_quantity(self, amount: int) -> bool:
        if amount <= 0 or amount > self._quantity_available:
            return False
        self._quantity_available -= amount
        return True

    def increase_quantity(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("Amount to increase cannot be negative")
        self._quantity_available += amount

    @abstractmethod
    def display_details(self) -> str:
        base_details = f"ID: {self._product_id}\nName: {self._name}\nPrice: ${self._price:.2f}\nAvailable: {self._quantity_available}"
        return base_details

    def to_dict(self) -> dict:
        return {
            "type": "base",
            "product_id": self._product_id,
            "name": self._name,
            "price": self._price,
            "quantity_available": self._quantity_available
        }

    def __str__(self) -> str:
        return f"{self._name} (ID: {self._product_id})"

    def __repr__(self) -> str:
        return f"Product(product_id='{self._product_id}', name='{self._name}', price={self._price}, quantity_available={self._quantity_available})"

class PhysicalProduct(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int, weight: float):
        super().__init__(product_id, name, price, quantity_available)
        self._weight = weight

    @property
    def weight(self) -> float:
        return self._weight

    def display_details(self) -> str:
        base_details = super().display_details()
        return f"{base_details}\nWeight: {self._weight} kg"

    def to_dict(self) -> dict:
        base_dict = super().to_dict()
        base_dict.update({
            "type": "physical",
            "weight": self._weight
        })
        return base_dict

    def __repr__(self) -> str:
        return f"PhysicalProduct(product_id='{self._product_id}', name='{self._name}', price={self._price}, quantity_available={self._quantity_available}, weight={self._weight})"

class DigitalProduct(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int, download_link: str):
        super().__init__(product_id, name, price, quantity_available)
        self._download_link = download_link

    @property
    def download_link(self) -> str:
        return self._download_link

    def display_details(self) -> str:
        base_details = super().display_details()
        return f"{base_details}\nDownload Link: {self._download_link}"

    def to_dict(self) -> dict:
        base_dict = super().to_dict()
        base_dict.update({
            "type": "digital",
            "download_link": self._download_link
        })
        return base_dict

    def __repr__(self) -> str:
        return f"DigitalProduct(product_id='{self._product_id}', name='{self._name}', price={self._price}, quantity_available={self._quantity_available}, download_link='{self._download_link}')"

class CartItem:
    def __init__(self, product: Product, quantity: int):
        self._product = product
        self._quantity = quantity

    @property
    def product(self) -> Product:
        return self._product

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = value

    def calculate_subtotal(self) -> float:
        return self._product.price * self._quantity

    def __str__(self) -> str:
        return f"Item: {self._product.name}, Quantity: {self._quantity}, Price: ${self._product.price:.2f}, Subtotal: ${self.calculate_subtotal():.2f}"

    def to_dict(self) -> dict:
        return {
            "product_id": self._product.product_id,
            "quantity": self._quantity
        }

    def __repr__(self) -> str:
        return f"CartItem(product={repr(self._product)}, quantity={self._quantity})"

class ShoppingCart:
    def __init__(self, product_catalog_file: str = 'products.json', cart_state_file: str = 'cart.json'):
        self._items: Dict[str, CartItem] = {}
        self._product_catalog_file = product_catalog_file
        self._cart_state_file = cart_state_file
        self._catalog: Dict[str, Product] = {}
        
        # Load initial data
        self._load_catalog()
        self._load_cart_state()

    def _load_catalog(self) -> None:
        try:
            with open(self._product_catalog_file, 'r') as f:
                catalog_data = json.load(f)
                
            for product_data in catalog_data.values():
                product_type = product_data.pop('type')
                if product_type == 'physical':
                    product = PhysicalProduct(**product_data)
                elif product_type == 'digital':
                    product = DigitalProduct(**product_data)
                else:
                    product = Product(**product_data)
                self._catalog[product.product_id] = product
                
        except FileNotFoundError:
            print(f"Product catalog file '{self._product_catalog_file}' not found. Starting with empty catalog.")
            self._catalog = {}

    def _load_cart_state(self) -> None:
        try:
            with open(self._cart_state_file, 'r') as f:
                cart_data = json.load(f)
                
            for item_data in cart_data.values():
                product_id = item_data['product_id']
                if product_id in self._catalog:
                    product = self._catalog[product_id]
                    self._items[product_id] = CartItem(product, item_data['quantity'])
                    
        except FileNotFoundError:
            print(f"Cart state file '{self._cart_state_file}' not found. Starting with empty cart.")
            self._items = {}

    def _save_catalog(self) -> None:
        catalog_data = {pid: product.to_dict() for pid, product in self._catalog.items()}
        with open(self._product_catalog_file, 'w') as f:
            json.dump(catalog_data, f, indent=2)

    def _save_cart_state(self) -> None:
        cart_data = {pid: item.to_dict() for pid, item in self._items.items()}
        with open(self._cart_state_file, 'w') as f:
            json.dump(cart_data, f, indent=2)

    def add_item(self, product_id: str, quantity: int) -> bool:
        if product_id not in self._catalog:
            print(f"Product with ID {product_id} not found in catalog.")
            return False
            
        product = self._catalog[product_id]
        if not product.decrease_quantity(quantity):
            print(f"Not enough stock available for {product.name}.")
            return False

        if product_id in self._items:
            self._items[product_id].quantity += quantity
        else:
            self._items[product_id] = CartItem(product, quantity)

        self._save_catalog()
        self._save_cart_state()
        return True

    def remove_item(self, product_id: str) -> bool:
        if product_id not in self._items:
            print(f"Item with ID {product_id} not found in cart.")
            return False

        item = self._items[product_id]
        item.product.increase_quantity(item.quantity)
        del self._items[product_id]

        self._save_catalog()
        self._save_cart_state()
        return True

    def update_quantity(self, product_id: str, new_quantity: int) -> bool:
        if product_id not in self._items:
            print(f"Item with ID {product_id} not found in cart.")
            return False

        item = self._items[product_id]
        old_quantity = item.quantity
        quantity_diff = new_quantity - old_quantity

        if quantity_diff > 0:
            if not item.product.decrease_quantity(quantity_diff):
                print(f"Not enough stock available for {item.product.name}.")
                return False
        elif quantity_diff < 0:
            item.product.increase_quantity(-quantity_diff)

        item.quantity = new_quantity

        self._save_catalog()
        self._save_cart_state()
        return True

    def get_total(self) -> float:
        return sum(item.calculate_subtotal() for item in self._items.values())

    def display_cart(self) -> None:
        if not self._items:
            print("Your shopping cart is empty.")
            return

        print("\nShopping Cart Contents:")
        print("-" * 50)
        for item in self._items.values():
            print(item)
        print("-" * 50)
        print(f"Grand Total: ${self.get_total():.2f}")

    def display_products(self) -> None:
        if not self._catalog:
            print("No products available in catalog.")
            return

        print("\nAvailable Products:")
        print("-" * 50)
        for product in self._catalog.values():
            print(product.display_details())
            print("-" * 50)

    def add_product_to_catalog(self, product: Product) -> None:
        self._catalog[product.product_id] = product
        self._save_catalog()

    def remove_product_from_catalog(self, product_id: str) -> bool:
        if product_id not in self._catalog:
            print(f"Product with ID {product_id} not found in catalog.")
            return False

        if product_id in self._items:
            print(f"Cannot remove product {product_id} as it exists in cart.")
            return False

        del self._catalog[product_id]
        self._save_catalog()
        return True

def get_product_details() -> dict:
    """Helper function to get product details from user input."""
    product_id = input("Enter product ID: ").strip()
    name = input("Enter product name: ").strip()
    
    while True:
        try:
            price = float(input("Enter product price: $"))
            if price < 0:
                raise ValueError("Price cannot be negative")
            break
        except ValueError as e:
            print(f"Invalid price: {e}")
    
    while True:
        try:
            quantity = int(input("Enter available quantity: "))
            if quantity < 0:
                raise ValueError("Quantity cannot be negative")
            break
        except ValueError as e:
            print(f"Invalid quantity: {e}")
    
    return {
        "product_id": product_id,
        "name": name,
        "price": price,
        "quantity_available": quantity
    }

def main():
    cart = ShoppingCart()
    
    while True:
        print("\n=== Online Shopping Cart ===")
        print("1. View Products")
        print("2. Add Product to Catalog")
        print("3. Remove Product from Catalog")
        print("4. Add Item to Cart")
        print("5. View Cart")
        print("6. Update Item Quantity")
        print("7. Remove Item from Cart")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == "1":
            cart.display_products()
            
        elif choice == "2":
            print("\nSelect product type:")
            print("1. Physical Product")
            print("2. Digital Product")
            print("3. Base Product")
            
            type_choice = input("Enter choice (1-3): ").strip()
            
            product_data = get_product_details()
            
            try:
                if type_choice == "1":
                    weight = float(input("Enter product weight (kg): "))
                    product = PhysicalProduct(**product_data, weight=weight)
                elif type_choice == "2":
                    download_link = input("Enter download link: ").strip()
                    product = DigitalProduct(**product_data, download_link=download_link)
                elif type_choice == "3":
                    product = Product(**product_data)
                else:
                    print("Invalid product type choice.")
                    continue
                
                cart.add_product_to_catalog(product)
                print(f"Product {product.name} added to catalog successfully!")
                
            except ValueError as e:
                print(f"Error adding product: {e}")
                
        elif choice == "3":
            product_id = input("Enter product ID to remove: ").strip()
            if cart.remove_product_from_catalog(product_id):
                print("Product removed from catalog successfully!")
                
        elif choice == "4":
            cart.display_products()
            product_id = input("\nEnter product ID to add: ").strip()
            
            while True:
                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity <= 0:
                        raise ValueError("Quantity must be positive")
                    break
                except ValueError as e:
                    print(f"Invalid quantity: {e}")
            
            if cart.add_item(product_id, quantity):
                print("Item added to cart successfully!")
                
        elif choice == "5":
            cart.display_cart()
            
        elif choice == "6":
            cart.display_cart()
            if not cart._items:
                continue
                
            product_id = input("\nEnter product ID to update: ").strip()
            
            while True:
                try:
                    new_quantity = int(input("Enter new quantity: "))
                    if new_quantity < 0:
                        raise ValueError("Quantity cannot be negative")
                    break
                except ValueError as e:
                    print(f"Invalid quantity: {e}")
            
            if cart.update_quantity(product_id, new_quantity):
                print("Cart updated successfully!")
                
        elif choice == "7":
            cart.display_cart()
            if not cart._items:
                continue
                
            product_id = input("\nEnter product ID to remove: ").strip()
            if cart.remove_item(product_id):
                print("Item removed from cart successfully!")
                
        elif choice == "8":
            print("\nThank you for shopping with us!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main() 