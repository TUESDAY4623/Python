# Online Shopping Cart

A console-based shopping cart application that demonstrates Object-Oriented Programming (OOP) principles in Python.

## Features

- View available products in catalog
- Add products to catalog (Physical, Digital, or Base products)
- Remove products from catalog
- Add items to shopping cart
- Update item quantities in cart
- Remove items from cart
- View cart contents with subtotals and grand total
- Persistent storage of catalog and cart data

## OOP Concepts Demonstrated

- **Class & Object Design**: Models real-world entities (Product, CartItem, ShoppingCart)
- **Encapsulation**: Private-like attributes with public methods/properties
- **Inheritance**: Base Product class with PhysicalProduct and DigitalProduct subclasses
- **Polymorphism**: Common interface (display_details()) with different implementations
- **Object Composition**: ShoppingCart contains CartItem objects, which contain Product objects
- **Magic Methods**: __str__, __repr__ for object representation
- **Error Handling**: Input validation and file operations

## Project Structure

- `shopping_cart.py`: Main module containing all classes and console interface
- `products.json`: JSON file storing product catalog data
- `cart.json`: JSON file storing shopping cart state

## Classes

1. **Product (Abstract Base Class)**
   - Base class for all products
   - Attributes: product_id, name, price, quantity_available
   - Methods: decrease_quantity, increase_quantity, display_details, to_dict

2. **PhysicalProduct (Product)**
   - Represents tangible goods
   - Additional attribute: weight
   - Overrides display_details and to_dict

3. **DigitalProduct (Product)**
   - Represents intangible goods (e.g., software, e-books)
   - Additional attribute: download_link
   - Overrides display_details and to_dict

4. **CartItem**
   - Represents a product in the shopping cart
   - Attributes: product reference, quantity
   - Methods: calculate_subtotal, to_dict

5. **ShoppingCart**
   - Manages the shopping cart functionality
   - Methods for adding/removing items, updating quantities
   - Handles persistence of catalog and cart data

## Usage

1. Run the application:
   ```bash
   python shopping_cart.py
   ```

2. Follow the menu options:
   - View Products
   - Add Product to Catalog
   - Remove Product from Catalog
   - Add Item to Cart
   - View Cart
   - Update Item Quantity
   - Remove Item from Cart
   - Exit

## Data Persistence

- Product catalog is saved to `products.json`
- Shopping cart state is saved to `cart.json`
- Data persists between application runs

## Error Handling

- Input validation for prices and quantities
- File operation error handling
- Stock management validation
- Product/cart item existence checks 