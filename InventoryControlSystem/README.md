# Inventory Control System

A command-line based Python application for managing products, stock quantities,
inventory searches, low-stock detection, stock operations, and inventory valuation.

---

## 1. Problem Statement

Managing inventory manually can make it difficult to keep product information,
stock quantities, and inventory values accurate.

The Inventory Control System provides a simple command-line solution for storing
and managing product information while allowing stock levels to be updated,
searched, monitored, and saved for future use.

The system is designed to provide reliable inventory operations with input
validation and error handling.

---

## 2. Objective

The main objective of this project is to build a clear and maintainable
command-line inventory management application using Python.

The application aims to:

- Maintain product information.
- Track available stock quantities.
- Add and remove stock safely.
- Search products quickly.
- Identify products with low stock.
- Update and delete product information.
- Calculate the total value of inventory.
- Preserve inventory data between program executions.
- Validate user input and handle invalid operations safely.
- Demonstrate modular Python programming and Object-Oriented Programming.

---

## 3. Features

### Product Management

The system allows users to:

- Add new products.
- View all products.
- Search products.
- Update existing product details.
- Delete products.
- Prevent duplicate product IDs.

### Stock Management

The system supports:

- Adding stock to an existing product.
- Removing stock from an existing product.
- Preventing removal of more stock than is currently available.
- Validating stock quantities.

### Inventory Monitoring

The application provides:

- Low-stock detection based on each product's minimum stock level.
- Inventory sorting by name.
- Inventory sorting by quantity.
- Inventory sorting by price.
- Total inventory value calculation.

### Data Persistence

Inventory information is stored in a JSON file.

When the application starts, previously saved inventory data is loaded.
When the application exits, the current inventory is saved.

### Validation and Error Handling

The application handles situations such as:

- Empty input.
- Invalid numeric input.
- Negative quantities.
- Invalid prices.
- Duplicate product IDs.
- Product IDs that do not exist.
- Attempts to remove more stock than available.
- Invalid menu selections.
- Invalid or unavailable inventory data.

---

## 4. Technologies Used

### Programming Language

- Python 3

### Python Concepts

The project uses:

- Object-Oriented Programming
- Classes and objects
- Functions
- Lists
- Dictionaries
- Loops
- Conditional statements
- Exception handling
- File handling
- JSON serialization and deserialization
- List comprehensions

### Standard Library Modules

The application uses Python's built-in modules:

- `json`
- `pathlib`
- `unittest`

No external Python packages are required.

---

## 5. Installation / Setup Instructions

### Prerequisites

Install Python 3 on the system.

Python can be checked from the terminal using:

```bash
python --version