# utilidades.py

def get_Cão_data():
    while True:
        try:
            name = input("Enter the Cão's name: ").strip()
            if not name:
                raise ValueError("Name cannot be empty!")
            breed = input("Enter the Cão's breed: ").strip()
            if not breed:
                raise ValueError("Breed cannot be empty!")
            return name, breed
        except ValueError as e:
            print(f"■■ {e}")
        except Exception as e:
            print(f"■■ Unexpected error: {e}")


def show_menu():
    print("""
--- MENU ---
1 - Wake up the Cão
2 - Feed the Cão
3 - Play with the Cão
4 - Check Cão's status
0 - Exit
""")
    return input("Choose an option: ").strip()
