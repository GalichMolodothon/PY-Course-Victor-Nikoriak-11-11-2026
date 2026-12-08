"""
Task 3 — Finish the phonebook

In class you built loading and saving JSON, adding an entry, searching by full name, and exiting.
Complete the remaining commands:

search by first name;
search by last name;
search by telephone number;
search by city or state;
delete a record by telephone number;
update a record by telephone number.
The application takes the phonebook filename as its first command-line argument. If the file is missing,
raise a clear error instead of silently starting with empty data. Save all records back to the same JSON file on exit.
Keep all program logic in functions.

Before you run delete for the first time, write in a comment what you expect the JSON file to look like afterwards.
Then open the file and compare your prediction with the result.
"""
import json
import sys
import math

def get_phonebook_path(argv=None) -> str:
    args = sys.argv if argv is None else argv
    if len(args) < 2 or not args[1].strip():
        raise ValueError(
            "Pass the phonebook JSON filename as the first command-line argument "
            "(for example: python phonebook.py phonebook.json)."
        )
    return args[1].strip()

def load_phonebook(filepath: str) -> dict:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"Phonebook file not found: '{filepath}'. Cannot start with empty data."
        ) from exc

    if not isinstance(data, dict):
        raise ValueError(
            f"Invalid format in '{filepath}': expected a JSON object at top level."
        )
    return data

def save_phonebook(filepath: str, phonebook: dict) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(phonebook, f, ensure_ascii=False, indent=4)

def _normalize_phone(phone: str) -> str:
    return phone.replace("+", "").replace(" ", "").replace("-", "").strip()

def _split_full_name(full_name: str) -> tuple[str, str]:
    parts = full_name.strip().rsplit(" ", 1)
    if len(parts) == 2:
        return parts[0], parts[1]
    return parts[0], ""

def add_contact(phonebook: dict, first: str, last: str, phone: str, balance: float, city: str) -> str:
    key = f"{first.strip()} {last.strip()}".strip()
    phonebook[key] = {
        "phone": phone.strip(),
        "balance": float(balance),
        "city": city.strip(),
    }
    return key

def search_by_full_name(phonebook: dict, full_name: str) -> dict:
    target = full_name.strip().lower()
    return {
        name: data
        for name, data in phonebook.items()
        if name.strip().lower() == target
    }

def search_by_first_name(phonebook: dict, first_name: str) -> dict:
    target = first_name.strip().lower()
    return {
        name: data
        for name, data in phonebook.items()
        if _split_full_name(name)[0].lower() == target
    }

def search_by_last_name(phonebook: dict, last_name: str) -> dict:
    target = last_name.strip().lower()
    return {
        name: data
        for name, data in phonebook.items()
        if _split_full_name(name)[1].lower() == target
    }

def search_by_phone(phonebook: dict, phone: str) -> dict:
    target = _normalize_phone(phone)
    return {
        name: data
        for name, data in phonebook.items()
        if _normalize_phone(str(data.get("phone", ""))) == target
    }

def search_by_city(phonebook: dict, city: str) -> dict:
    target = city.strip().lower()
    return {
        name: data
        for name, data in phonebook.items()
        if str(data.get("city", "")).strip().lower() == target
    }

def delete_by_phone(phonebook: dict, phone: str) -> str | None:
    target = _normalize_phone(phone)
    for name, data in list(phonebook.items()):
        if _normalize_phone(str(data.get("phone", ""))) == target:
            del phonebook[name]
            return name
    return None

def update_by_phone(
    phonebook: dict,
    old_phone: str,
    first: str,
    last: str,
    new_phone: str,
    balance: float,
    city: str,
) -> str | None:
    target = _normalize_phone(old_phone)
    for old_key, data in list(phonebook.items()):
        if _normalize_phone(str(data.get("phone", ""))) == target:
            new_key = f"{first.strip()} {last.strip()}".strip()
            updated_record = {
                "phone": new_phone.strip(),
                "balance": float(balance),
                "city": city.strip(),
            }
            if new_key != old_key:
                del phonebook[old_key]
            phonebook[new_key] = updated_record
            return new_key
    return None

def _read_balance(prompt: str = "Баланс рахунку: ") -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            print("❌ Введіть коректне число (наприклад, 150 або 49.99).")
            continue

        if not math.isfinite(value):
            print("❌ Значення має бути скінченним числом.")
            continue

        return value

def print_result(contacts: dict) -> None:
    name_col = "Ім'я"
    phone_col = "Телефон"
    balance_col = "Баланс"
    city_col = "Місто"

    print(f"| {name_col:<24} | {phone_col:<14} | {balance_col:>10} | {city_col:<14} |")
    for full_name, data in contacts.items():
        city_val = data.get("city") or "-"
        balance_val = float(data.get("balance", 0.0))
        print(f"| {full_name:<24} | {data['phone']:<14} | ${balance_val:>9.2f} | {city_val:<14} |")

def print_menu() -> None:
    print("\n--- МЕНЮ ТЕЛЕФОННОЇ КНИГИ ---")
    print("1. Додати контакт")
    print("2. Знайти контакт за повним ім'ям")
    print("3. Вийти та зберегти")
    print("4. Пошук за ім'ям")
    print("5. Пошук за прізвищем")
    print("6. Пошук за номером телефону")
    print("7. Пошук за містом або штатом")
    print("8. Видалити запис за номером телефону")
    print("9. Оновити запис за номером телефону")

def _show_search_matches(matches: dict, query: str) -> None:
    if matches:
        print_result(matches)
    else:
        print(f"❌ '{query}' не знайдено")

def run_menu(phonebook: dict) -> None:
    while True:
        print_menu()
        choice = input("Введіть вибір: ").strip()

        if choice == "1":
            first = input("Ім'я: ")
            last = input("Прізвище: ")
            phone = input("Телефон: ")
            city = input("Місто: ")
            balance = _read_balance("Баланс рахунку: ")
            key = add_contact(phonebook, first, last, phone, balance, city)
            print(f"✅ Контакт '{key}' додано!")

        elif choice == "2":
            full_name = input("Введіть повне ім'я: ")
            _show_search_matches(search_by_full_name(phonebook, full_name), full_name)

        elif choice == "3":
            break

        elif choice == "4":
            first = input("Ім'я: ")
            _show_search_matches(search_by_first_name(phonebook, first), first)

        elif choice == "5":
            last = input("Прізвище: ")
            _show_search_matches(search_by_last_name(phonebook, last), last)

        elif choice == "6":
            phone = input("Телефон: ")
            _show_search_matches(search_by_phone(phonebook, phone), phone)

        elif choice == "7":
            city = input("Місто або штат: ")
            _show_search_matches(search_by_city(phonebook, city), city)

        elif choice == "8":
            phone = input("Телефон: ")
            removed_name = delete_by_phone(phonebook, phone)
            if removed_name:
                print(f"🗑️ Видалено контакт '{removed_name}' ({phone})")
            else:
                print(f"❌ '{phone}' не знайдено")

        elif choice == "9":
            old_phone = input("Введіть поточний телефон запису: ")
            if not search_by_phone(phonebook, old_phone):
                print(f"❌ '{old_phone}' не знайдено")
                continue

            first = input("Нове ім'я: ")
            last = input("Нове прізвище: ")
            new_phone = input("Новий телефон: ")
            city = input("Нове місто або штат: ")
            balance = _read_balance("Новий баланс рахунку: ")

            updated_key = update_by_phone(
                phonebook, old_phone, first, last, new_phone, balance, city
            )
            print(f"✅ Запис оновлено: '{updated_key}'")

        else:
            print("Невірний вибір. Спробуй ще раз.")

def main(argv=None) -> None:
    filepath = get_phonebook_path(argv)
    phonebook = load_phonebook(filepath)
    print("Завантажено існуючу телефонну книгу!")
    run_menu(phonebook)
    save_phonebook(filepath, phonebook)
    print("💾 Дані збережено. До побачення!")


if __name__ == "__main__":
    main()

"""
Before you run delete for the first time, write in a comment what you expect the JSON file to look like afterwards.
Then open the file and compare your prediction with the result.
Answer:
The record will be deleted with shifting all data on one deleted row.
"""