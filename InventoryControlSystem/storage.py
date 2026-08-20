import json
from pathlib import Path

from inventory import Product


class InventoryStorage:
    """Saves and loads inventory data using JSON."""

    def __init__(self, file_path="data/inventory.json"):
        self.file_path = Path(file_path)
        self.create_file_if_needed()

    def create_file_if_needed(self):
        """Create the data folder and JSON file if necessary."""

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def save(self, inventory):
        """Save all products to the JSON file."""

        data = [
            product.to_dict()
            for product in inventory.products
        ]

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self, inventory):
        """Load products from the JSON file."""

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

        except json.JSONDecodeError:
            raise ValueError(
                "The inventory file contains invalid JSON."
            )

        except OSError as error:
            raise OSError(
                f"Could not read inventory file: {error}"
            )

        if not isinstance(data, list):
            raise ValueError(
                "Inventory file must contain a list of products."
            )

        inventory.products.clear()

        for item in data:
            inventory.products.append(
                Product.from_dict(item)
            )