"""
Week 9 – Portfolio Integration
Main menu-driven CLI to connect Week 2–7 tasks into one program.
"""

from functions import joins_module, powerset_module, testing_module

def main_menu():
    while True:
        print("\n=== Portfolio App Menu ===")
        print("1. Run JOIN queries (Week 3)")
        print("2. Generate Power Set (Week 6)")
        print("3. Run Debugging/Testing demo (Week 7)")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            joins_module.run_joins()
        elif choice == "2":
            powerset_module.run_powerset()
        elif choice == "3":
            testing_module.run_tests()
        elif choice == "4":
            print("Exiting Portfolio App. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()
