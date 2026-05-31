import pickle
from cmd_parser import parse_input
from handlers import add_contact, birthdays, change_contact, show_phone, show_all, add_birthday, show_birthday
from classes import AddressBook

def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()
 
def main():
    contacts = load_data()
 
    commands = {
        "add":    add_contact,
        "change": change_contact,
        "phone":  show_phone,
        "all":    show_all,
        "add-birthday": add_birthday,
        "show-birthday": show_birthday,
        "birthdays": birthdays
    }
 
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
 
        match command:
            case "exit" | "close":
                save_data(contacts)
                print("Good bye!")
                break
            case "hello":
                print("How can I help you?")
            case cmd if cmd in commands:
                print(commands[cmd](args, contacts))
            case _:
                print("Invalid command.")
 
 
if __name__ == "__main__":
    main()