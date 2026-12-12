
import json

inventory = {}
DEFAULT_JSON_FILE = "inventory.json"


def add_item(item, price, stock, language):
    if item in inventory:
        if language == "1":
            print(f"Blad: Produkt '{item}' już istnieje.")
        else:
            print(f"Error: Item '{item}' already exists.")
        return

    try:
        inventory[item] = {
            "price": float(price),
            "stock": int(stock)
        }

        if language == "1":
            print(f"Dodano produkt '{item}'.")
        else:
            print(f"Item '{item}' added successfully.")

    except ValueError:
        if language == "1":
            print("Błąd: Cena i ilość muszą być liczbami.")
        else:
            print("Error: Price and stock must be numeric.")


def update_stock(item, quantity, language):
    if item not in inventory:
        if language == "1":
            print(f"Błąd: Produkt '{item}' nie istnieje.")
        else:
            print(f"Error: Item '{item}' not found.")
        return

    try:
        new_stock = inventory[item]["stock"] + int(quantity)

        if new_stock < 0:
            if language == "1":
                print("Błąd: Niewystarczająca ilość produktu.")
            else:
                print("Error: Insufficient stock.")
        else:
            inventory[item]["stock"] = new_stock

            if language == "1":
                print("Zaktualizowano stan magazynowy.")
            else:
                print("Stock updated successfully.")

    except ValueError:
        if language == "1":
            print("Błąd: Ilość musi być liczbą całkowitą.")
        else:
            print("Error: Quantity must be an integer.")


def check_availability(item):
    if item not in inventory:
        return None

    return inventory[item]["stock"]


def save_inventory(filename, language):
    """Save the current inventory dictionary to a JSON file."""
    path = filename.strip() or DEFAULT_JSON_FILE
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(inventory, file, ensure_ascii=False, indent=4)
        if language == "1":
            print(f"Zapisano magazyn do pliku '{path}'.")
        else:
            print(f"Inventory saved to '{path}'.")
    except OSError as error:
        if language == "1":
            print(f"Błąd zapisu pliku: {error}")
        else:
            print(f"Error saving file: {error}")


def load_inventory(filename, language):
    """Load and validate inventory data from a JSON file."""
    path = filename.strip() or DEFAULT_JSON_FILE
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid root structure")

        validated = {}
        for item, details in data.items():
            if (
                not isinstance(item, str)
                or not isinstance(details, dict)
                or "price" not in details
                or "stock" not in details
                or isinstance(details["price"], bool)
                or isinstance(details["stock"], bool)
                or not isinstance(details["price"], (int, float))
                or not isinstance(details["stock"], int)
            ):
                raise ValueError("Invalid item structure")
            validated[item] = {
                "price": float(details["price"]),
                "stock": details["stock"]
            }

        inventory.clear()
        inventory.update(validated)

        if language == "1":
            print(f"Wczytano magazyn z pliku '{path}' (liczba produktów: {len(inventory)}).")
        else:
            print(f"Inventory loaded from '{path}' (items: {len(inventory)}).")
    except FileNotFoundError:
        if language == "1":
            print(f"Błąd: Plik '{path}' nie istnieje.")
        else:
            print(f"Error: File '{path}' not found.")
    except (json.JSONDecodeError, ValueError, TypeError):
        if language == "1":
            print(f"Błąd: Nieprawidłowy format danych w pliku '{path}'.")
        else:
            print(f"Error: Invalid JSON data format in '{path}'.")
    except OSError as error:
        if language == "1":
            print(f"Błąd odczytu pliku: {error}")
        else:
            print(f"Error reading file: {error}")


# LANGUAGE SELECTION

print("==============================")
print("   INVENTORY MANAGEMENT")
print("==============================")
print("1. Polski")
print("2. English")

language = input("Choose language / Wybierz język: ")

while language not in ["1", "2"]:
    print("Invalid choice / Nieprawidłowy wybór")
    language = input("Choose language / Wybierz język: ")


# MAIN MENU

while True:

    if language == "1":
        print("\n===== MENU MAGAZYNU =====")
        print("1. Dodaj produkt")
        print("2. Zaktualizuj stan magazynowy")
        print("3. Sprawdź dostępność")
        print("4. Pokaż wszystkie produkty")
        print("5. Zapisz do pliku JSON")
        print("6. Wczytaj z pliku JSON")
        print("7. Wyjdź")

        choice = input("Wybierz opcję: ")

    else:
        print("\n===== INVENTORY MENU =====")
        print("1. Add item")
        print("2. Update stock")
        print("3. Check availability")
        print("4. Show all items")
        print("5. Save to JSON file")
        print("6. Load from JSON file")
        print("7. Exit")

        choice = input("Choose an option: ")


    # ADD ITEM

    if choice == "1":

        if language == "1":
            item = input("Podaj nazwę produktu: ")
            price = input("Podaj cenę: ")
            stock = input("Podaj ilość: ")
        else:
            item = input("Enter item name: ")
            price = input("Enter price: ")
            stock = input("Enter stock: ")

        add_item(item, price, stock, language)


    # UPDATE STOCK

    elif choice == "2":

        if language == "1":
            item = input("Podaj nazwę produktu: ")
            quantity = input("Podaj zmianę ilości (+/-): ")
        else:
            item = input("Enter item name: ")
            quantity = input("Enter quantity (+/-): ")

        update_stock(item, quantity, language)


    # CHECK AVAILABILITY

    elif choice == "3":

        if language == "1":
            item = input("Podaj nazwę produktu: ")
            result = check_availability(item)

            if result is None:
                print("Nie znaleziono produktu.")
            else:
                print("Dostępna ilość:", result)

        else:
            item = input("Enter item name: ")
            result = check_availability(item)

            if result is None:
                print("Item not found.")
            else:
                print("Available stock:", result)


    # SHOW ALL ITEMS

    elif choice == "4":

        if not inventory:
            if language == "1":
                print("Magazyn jest pusty.")
            else:
                print("Inventory is empty.")

        else:
            for item, data in inventory.items():

                if language == "1":
                    print(
                        item,
                        "- Cena:", data["price"],
                        "- Ilość:", data["stock"]
                    )

                else:
                    print(
                        item,
                        "- Price:", data["price"],
                        "- Stock:", data["stock"]
                    )


    # SAVE TO JSON

    elif choice == "5":

        if language == "1":
            filename = input(f"Podaj nazwę pliku (domyślnie {DEFAULT_JSON_FILE}): ")
        else:
            filename = input(f"Enter filename (default {DEFAULT_JSON_FILE}): ")

        save_inventory(filename, language)


    # LOAD FROM JSON

    elif choice == "6":

        if language == "1":
            filename = input(f"Podaj nazwę pliku (domyślnie {DEFAULT_JSON_FILE}): ")
        else:
            filename = input(f"Enter filename (default {DEFAULT_JSON_FILE}): ")

        load_inventory(filename, language)


    # EXIT

    elif choice == "7":

        if language == "1":
            print("Do widzenia!")
        else:
            print("Goodbye!")

        break


    # INVALID OPTION

    else:

        if language == "1":
            print("Nieprawidłowa opcja. Spróbuj ponownie.")
        else:
            print("Invalid option. Try again.")
