import os
from datetime import datetime


class JournalManager:
    def __init__(self):
        self.file_name = "journal.txt"

    # Add a new journal entry
    def add_entry(self):
        try:
            entry = input("Write your journal entry: ")

            if entry.strip() == "":
                print("Error: Journal entry cannot be empty.")
                return

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            with open(self.file_name, "a") as file:
                file.write("Date and Time: " + current_time + "\\n")
                file.write("Entry: " + entry + "\\n")
                file.write("-" * 40 + "\\n")

            print("Journal entry added successfully.")

        except PermissionError:
            print("Error: Permission denied. Cannot write to the journal file.")

        except OSError as error:
            print("File error:", error)

    # View all journal entries
    def view_entries(self):
        try:
            with open(self.file_name, "r") as file:
                entries = file.read()

            if entries.strip() == "":
                print("No journal entries found.")
            else:
                print("\\n--- All Journal Entries ---")
                print(entries)

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")

        except OSError as error:
            print("File error:", error)

    # Search entries by keyword or date
    def search_entry(self):
        search_text = input("Enter a keyword or date to search: ").strip()

        if search_text == "":
            print("Search input cannot be empty.")
            return

        try:
            with open(self.file_name, "r") as file:
                entries = file.read()

            if entries.strip() == "":
                print("No journal entries found.")
                return

            matching_entries = []
            current_entry = ""

            for line in entries.splitlines():
                if line.startswith("Date and Time:"):
                    if current_entry != "":
                        if search_text.lower() in current_entry.lower():
                            matching_entries.append(current_entry)
                    current_entry = line + "\\n"
                else:
                    current_entry += line + "\\n"

            # Check the final entry too
            if current_entry != "":
                if search_text.lower() in current_entry.lower():
                    matching_entries.append(current_entry)

            if len(matching_entries) > 0:
                print("\\n--- Search Results ---")
                for entry in matching_entries:
                    print(entry)
                    print("-" * 40)
            else:
                print("No matching journal entries found.")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")

        except OSError as error:
            print("File error:", error)

    # Delete all journal entries
    def delete_all_entries(self):
        if not os.path.exists(self.file_name):
            print("No journal entries to delete.")
            return

        confirmation = input(
            "Are you sure you want to delete all entries? (yes/no): "
        ).lower().strip()

        if confirmation == "yes":
            try:
                os.remove(self.file_name)
                print("All journal entries have been deleted.")

            except FileNotFoundError:
                print("No journal entries to delete.")

            except PermissionError:
                print("Error: Permission denied. Cannot delete the journal file.")

            except OSError as error:
                print("File error:", error)
        else:
            print("Delete operation cancelled.")

    # Main menu
    def menu(self):
        while True:
            print("\\Welcme to Personal Journal Manager!")
            print("please select an option:")
            print("\n1. Add a New Entry")
            print("2. View All Entries")
            print("3. Search for an Entry")
            print("4. Delete All Entries")
            print("5. Exit")

            choice = input("User input: ").strip()

            if choice == "1":
                self.add_entry()

            elif choice == "2":
                self.view_entries()

            elif choice == "3":
                self.search_entry()

            elif choice == "4":
                self.delete_all_entries()

            elif choice == "5":
                print("Thank you for using Personal Journal Manager. Goodbye!")
                break

            else:
                print("Invalid option. Please select a valid option from the menu.")


# Create an object and start the program
journal = JournalManager()
journal.menu()
