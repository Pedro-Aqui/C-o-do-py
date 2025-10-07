# main.py

from Cão import Cão
from utilidades import get_Cão_data, show_menu


def main():
    print("■ Welcome to the Cão Simulation! ■")
    name, breed = get_Cão_data()
    Cão = Cão(name, breed)

    while True:
        try:
            choice = show_menu()
            if choice == "1":
                Cão.wake_up()
            elif choice == "2":
                Cão.feed()
            elif choice == "3":
                Cão.play()
            elif choice == "4":
                Cão.status()
            elif choice == "0":
                print("Goodbye! ■")
                break
            else:
                print("■ Invalid option!")

            if not Cão.alive:
                print(f"■ Game over! {Cão.name} has died...")
                break

        except KeyboardInterrupt:
            print("\n■■ Program interrupted by user.")
            break
        except Exception as e:
            print(f"■■ Unexpected error in menu: {e}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"■■ Fatal error: {e}")
