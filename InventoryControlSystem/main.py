from InventoryControlSystem.inventory import Inventory, Product
from InventoryControlSystem.storage import InventoryStorage


def print_title(title):
    """Print a formatted section title."""

    print()
    print("=" * 70)
    print(title.center(70))
    print("=" * 70)


def show_menu():
    """Display the main menu."""

    print_title("INVENTORY CONTROL SYSTEM")

    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Add Stock")
    print("7. Remove Stock")
    print("8. Low Stock Report")
    print("9. Sort Products")
    print("10. View Inventory Value")
    print("11. Save Inventory")
    print("0. Exit")


def get_text(prompt):
    """Get non-empty text from the user."""

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Error: This field cannot be empty.")


def get_non_negative_integer(prompt):
    """Get an integer that is zero or greater."""

    while True:
        try:
            value = int(input(prompt).strip())

            if value < 0:
                print("Error: Enter zero or a positive number.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid whole number.")


def get_positive_integer(prompt):
    """Get an integer greater than zero."""

    while True:
        try:
            value = int(input(prompt).strip())

            if value <= 0:
                print("Error: Enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid whole number.")


def get_positive_float(prompt):
    """Get a decimal number greater than zero."""

    while True:
        try:
            value = float(input(prompt).strip())

            if value <= 0:
                print("Error: Enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid number.")


def display_products(products):
    """Display products in a readable table."""

    if not products:
        print("\nNo products found.")
        return

    print()
    print(
        f"{'ID':<12}"
        f"{'Name':<22}"
        f"{'Category':<18}"
        f"{'Qty':<8}"
        f"{'Price':<12}"
        f"{'Min':<8}"
    )

    print("-" * 80)

    for product in products:
        print(
            f"{product.product_id:<12}"
            f"{product.name:<22}"
            f"{product.category:<18}"
            f"{product.quantity:<8}"
            f"{product.price:<12.2f}"
            f"{product.minimum_stock:<8}"
        )


def add_product(inventory):
    """Ask for product information and add a product."""

    print_title("ADD PRODUCT")

    product_id = get_text("Product ID: ")
    name = get_text("Product name: ")
    category = get_text("Category: ")
    quantity = get_non_negative_integer("Quantity: ")
    price = get_positive_float("Price: ")
    minimum_stock = get_non_negative_integer("Minimum stock level: ")

    product = Product(
        product_id,
        name,
        category,
        quantity,
        price,
        minimum_stock
    )

    inventory.add_product(product)

    print("\nProduct added successfully.")


def view_products(inventory):
    """Display every product."""

    print_title("ALL PRODUCTS")

    display_products(inventory.products)


def search_products(inventory):
    """Search for products."""

    print_title("SEARCH PRODUCT")

    keyword = get_text(
        "Enter product ID, name, or category: "
    )

    results = inventory.search(keyword)

    display_products(results)


def update_product(inventory):
    """Update an existing product."""

    print_title("UPDATE PRODUCT")

    product_id = get_text("Product ID: ")

    product = inventory.find_product(product_id)

    if product is None:
        print("Error: Product not found.")
        return

    print("\nPress Enter to keep the current value.")

    name = input(
        f"Name [{product.name}]: "
    ).strip()

    category = input(
        f"Category [{product.category}]: "
    ).strip()

    price_input = input(
        f"Price [{product.price:.2f}]: "
    ).strip()

    minimum_input = input(
        f"Minimum stock [{product.minimum_stock}]: "
    ).strip()

    name = name or None
    category = category or None

    price = None

    if price_input:
        try:
            price = float(price_input)

            if price <= 0:
                print("Error: Price must be greater than zero.")
                return

        except ValueError:
            print("Error: Invalid price.")
            return

    minimum_stock = None

    if minimum_input:
        try:
            minimum_stock = int(minimum_input)

            if minimum_stock < 0:
                print("Error: Minimum stock cannot be negative.")
                return

        except ValueError:
            print("Error: Invalid minimum stock.")
            return

    inventory.update_product(
        product_id,
        name=name,
        category=category,
        price=price,
        minimum_stock=minimum_stock
    )

    print("\nProduct updated successfully.")


def delete_product(inventory):
    """Delete a product after confirmation."""

    print_title("DELETE PRODUCT")

    product_id = get_text("Product ID: ")

    product = inventory.find_product(product_id)

    if product is None:
        print("Error: Product not found.")
        return

    print(f"Product: {product.name}")

    confirmation = input(
        "Are you sure you want to delete it? (y/n): "
    ).strip().lower()

    if confirmation == "y":
        inventory.delete_product(product_id)
        print("Product deleted successfully.")
    else:
        print("Delete cancelled.")


def add_stock(inventory):
    """Add stock to a product."""

    print_title("ADD STOCK")

    product_id = get_text("Product ID: ")
    quantity = get_positive_integer("Quantity to add: ")

    inventory.add_stock(product_id, quantity)

    print("Stock added successfully.")


def remove_stock(inventory):
    """Remove stock from a product."""

    print_title("REMOVE STOCK")

    product_id = get_text("Product ID: ")
    quantity = get_positive_integer("Quantity to remove: ")

    inventory.remove_stock(product_id, quantity)

    print("Stock removed successfully.")


def show_low_stock(inventory):
    """Display products with low stock."""

    print_title("LOW STOCK REPORT")

    products = inventory.get_low_stock_products()

    if not products:
        print("No products are currently low in stock.")
        return

    display_products(products)


def sort_products(inventory):
    """Sort products using the selected option."""

    print_title("SORT PRODUCTS")

    print("1. Sort by Name")
    print("2. Sort by Quantity")
    print("3. Sort by Price")

    choice = input("Choose sorting method: ").strip()

    if choice == "1":
        products = inventory.sort_by_name()

    elif choice == "2":
        products = inventory.sort_by_quantity()

    elif choice == "3":
        products = inventory.sort_by_price()

    else:
        print("Error: Invalid sorting option.")
        return

    display_products(products)


def show_inventory_value(inventory):
    """Display the total value of the inventory."""

    print_title("INVENTORY VALUE")

    total = inventory.total_inventory_value()

    print(f"Total inventory value: {total:.2f}")


def main():
    """Start and run the application."""

    inventory = Inventory()
    storage = InventoryStorage()

    try:
        storage.load(inventory)
        print("Saved inventory loaded successfully.")

    except (ValueError, OSError) as error:
        print(f"Warning: {error}")
        print("Starting with an empty inventory.")

    while True:
        show_menu()

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                add_product(inventory)

            elif choice == "2":
                view_products(inventory)

            elif choice == "3":
                search_products(inventory)

            elif choice == "4":
                update_product(inventory)

            elif choice == "5":
                delete_product(inventory)

            elif choice == "6":
                add_stock(inventory)

            elif choice == "7":
                remove_stock(inventory)

            elif choice == "8":
                show_low_stock(inventory)

            elif choice == "9":
                sort_products(inventory)

            elif choice == "10":
                show_inventory_value(inventory)

            elif choice == "11":
                storage.save(inventory)
                print("Inventory saved successfully.")

            elif choice == "0":
                storage.save(inventory)
                print("\nInventory saved.")
                print("Thank you for using the Inventory Control System!")
                break

            else:
                print("Error: Please choose a valid menu option.")

        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()