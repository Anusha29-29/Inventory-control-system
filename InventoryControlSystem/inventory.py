class Product:
    """Represents one product in the inventory."""

    def __init__(self, product_id, name, category, quantity, price, minimum_stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price
        self.minimum_stock = minimum_stock

    def to_dict(self):
        """Convert the product into a dictionary for JSON storage."""
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "price": self.price,
            "minimum_stock": self.minimum_stock
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Product object from saved dictionary data."""
        return cls(
            data["product_id"],
            data["name"],
            data["category"],
            data["quantity"],
            data["price"],
            data["minimum_stock"]
        )


class Inventory:
    """Manages all products and inventory operations."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a new product."""

        if self.find_product(product.product_id) is not None:
            raise ValueError("A product with this ID already exists.")

        self.products.append(product)

    def find_product(self, product_id):
        """Find a product by its ID."""

        for product in self.products:
            if product.product_id.lower() == product_id.lower():
                return product

        return None

    def search(self, keyword):
        """Search by product ID, name, or category."""

        keyword = keyword.lower()

        return [
            product
            for product in self.products
            if keyword in product.product_id.lower()
            or keyword in product.name.lower()
            or keyword in product.category.lower()
        ]

    def update_product(
        self,
        product_id,
        name=None,
        category=None,
        price=None,
        minimum_stock=None
    ):
        """Update the details of an existing product."""

        product = self.find_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        if name is not None:
            product.name = name

        if category is not None:
            product.category = category

        if price is not None:
            if price <= 0:
                raise ValueError("Price must be greater than zero.")
            product.price = price

        if minimum_stock is not None:
            if minimum_stock < 0:
                raise ValueError("Minimum stock cannot be negative.")
            product.minimum_stock = minimum_stock

    def delete_product(self, product_id):
        """Delete a product from the inventory."""

        product = self.find_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        self.products.remove(product)

    def add_stock(self, product_id, quantity):
        """Increase the stock quantity."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        product = self.find_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        product.quantity += quantity

    def remove_stock(self, product_id, quantity):
        """Decrease the stock quantity."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        product = self.find_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        if quantity > product.quantity:
            raise ValueError(
                f"Not enough stock. Available quantity: {product.quantity}"
            )

        product.quantity -= quantity

    def get_low_stock_products(self):
        """Return products whose quantity is at or below minimum stock."""

        return [
            product
            for product in self.products
            if product.quantity <= product.minimum_stock
        ]

    def sort_by_name(self):
        """Return products sorted alphabetically by name."""

        return sorted(
            self.products,
            key=lambda product: product.name.lower()
        )

    def sort_by_quantity(self):
        """Return products sorted by quantity."""

        return sorted(
            self.products,
            key=lambda product: product.quantity
        )

    def sort_by_price(self):
        """Return products sorted by price."""

        return sorted(
            self.products,
            key=lambda product: product.price
        )

    def total_inventory_value(self):
        """Calculate the total value of all stock."""

        return sum(
            product.quantity * product.price
            for product in self.products
        )