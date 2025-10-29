import json
import logging
from datetime import datetime

# -------------------------
# Setup logging configuration
# -------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """
    Add an item to the inventory with proper input validation.
    """
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        logging.error("Invalid input types for item or quantity.")
        return

    if qty <= 0:
        logging.warning("Quantity must be positive to add items.")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info(f"Added {qty} of {item} to stock.")


def remove_item(item, qty):
    """
    Remove an item from the inventory safely.
    """
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.error("Invalid input types for item or quantity.")
        return

    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
        logging.info(f"Removed {qty} of {item}.")
    except KeyError:
        logging.warning(f"Attempted to remove '{item}', but it was not found in inventory.")


def get_qty(item):
    """Get the quantity of a given item."""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
            logging.info("Data loaded successfully.")
    except FileNotFoundError:
        logging.warning("Inventory file not found. Starting with empty data.")
    except json.JSONDecodeError:
        logging.error("Error decoding JSON file. Starting with empty data.")


def save_data(file="inventory.json"):
    """Save inventory data to a JSON file."""
    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(stock_data, f, indent=4)
            logging.info("Data saved successfully.")
    except OSError as e:
        logging.error(f"Error saving data: {e}")


def print_data():
    """Print current inventory report."""
    logging.info("Inventory Report:")
    for item, qty in stock_data.items():
        logging.info(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return a list of items below the given stock threshold."""
    result = [item for item, qty in stock_data.items() if qty < threshold]
    return result


def main():
    """Main function to demonstrate inventory operations."""
    add_item("apple", 10)
    add_item("banana", 5)
    add_item("orange", 10)

    remove_item("apple", 3)
    remove_item("grape", 1)  # non-existing

    logging.info(f"Apple stock: {get_qty('apple')}")
    logging.info(f"Low items: {check_low_items()}")

    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
