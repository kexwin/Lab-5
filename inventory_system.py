"""
This module implements a basic inventory management system
using an object-oriented approach.
"""

import json
from datetime import datetime


class InventorySystem:
    """
    Manages an inventory of items, including adding, removing,
    loading, saving, and reporting.
    """

    def __init__(self, stock_file="inventory.json"):
        """
        Initializes the InventorySystem.

        Args:
            stock_file (str): The file to load/save inventory data.
        """
        self.stock_file = stock_file
        self.stock_data = self.load_data()
        self.logs = []

    def add_item(self, item="default", qty=0):
        """
        Adds a specified quantity of an item to the stock.
        Appends a log entry to the internal logs.

        Args:
            item (str): The name of the item to add.
            qty (int): The quantity to add.
        """
        if not item or not isinstance(qty, int):
            print(f"Error: Invalid item '{item}' or quantity '{qty}'.")
            return

        self.stock_data[item] = self.stock_data.get(item, 0) + qty
        self.logs.append(f"{str(datetime.now())}: Added {qty} of {item}")

    def remove_item(self, item, qty):
        """
        Removes a specified quantity of an item from the stock.
        If stock goes to 0 or less, the item is removed.

        Args:
            item (str): The name of the item to remove.
            qty (int): The quantity to remove.
        """
        if not isinstance(qty, int):
            print(f"Error: Invalid quantity '{qty}'.")
            return

        try:
            self.stock_data[item] -= qty
            if self.stock_data[item] <= 0:
                del self.stock_data[item]
            self.logs.append(f"{str(datetime.now())}: Removed {qty} of {item}")
        except KeyError:
            print(f"Warning: Tried to remove '{item}' which is not in stock.")

    def get_qty(self, item):
        """
        Returns the current quantity of a specific item.

        Args:
            item (str): The name of the item to query.

        Returns:
            int: The quantity of the item, or 0 if not found.
        """
        return self.stock_data.get(item, 0)

    def load_data(self):
        """
        Loads the stock data from this instance's stock_file.

        Returns:
            dict: The loaded stock data, or an empty dict on error.
        """
        try:
            with open(self.stock_file, "r", encoding="utf-8") as f:
                data = json.loads(f.read())
                print(f"Data loaded from {self.stock_file}")
                return data
        except FileNotFoundError:
            print(f"Warning: {self.stock_file} not found. Starting empty.")
            return {}
        except json.JSONDecodeError:
            print(f"Error: Could not decode {self.stock_file}. Starting empty.")
            return {}

    def save_data(self):
        """Saves the current stock data to this instance's stock_file."""
        try:
            with open(self.stock_file, "w", encoding="utf-8") as f:
                f.write(json.dumps(self.stock_data, indent=2))
                print(f"Data saved to {self.stock_file}")
        except IOError as e:
            print(f"Error saving data to {self.stock_file}: {e}")

    def print_data(self):
        """Prints a report of all items and their quantities."""
        print("\n" + "Items Report" + "\n" + "-" * 20)
        if not self.stock_data:
            print("Inventory is empty.")
        else:
            for item, qty in self.stock_data.items():
                print(f"{item} -> {qty}")
        print("-" * 20)

    def check_low_items(self, threshold=5):
        """
        Returns a list of items below a given stock threshold.

        Args:
            threshold (int, optional): The stock level to check against.

        Returns:
            list: A list of item names that are below the threshold.
        """
        return [item for item, qty in self.stock_data.items()
                if qty < threshold]

    def print_logs(self):
        """Prints all log entries from the session."""
        print("\nLog Entries:\n" + "-" * 20)
        if not self.logs:
            print("No log entries for this session.")
        else:
            for entry in self.logs:
                print(entry)
        print("-" * 20)


def main():
    """
    Main function to run the inventory system demo.
    It instantiates and uses the InventorySystem class.
    """
    # Initialize the system. This also loads data.
    inventory = InventorySystem(stock_file="inventory.json")

    # Perform operations
    inventory.add_item("apple", 10)
    inventory.add_item("banana", 20)

    # Example of invalid types
    inventory.add_item(123, "ten")  # Handled by our type check

    inventory.remove_item("apple", 3)
    inventory.remove_item("orange", 1)  # Will print a warning

    # Print reports
    print(f"\nApple stock: {inventory.get_qty('apple')}")
    print(f"Low items: {inventory.check_low_items()}")

    # Print data to console
    inventory.print_data()

    # Print session logs
    inventory.print_logs()

    # Save data back to file
    inventory.save_data()


if __name__ == "__main__":
    main()