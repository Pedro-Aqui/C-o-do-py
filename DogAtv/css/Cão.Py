# Cachiorro.py

class Cão:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.hunger = 0
        self.tiredness = 0
        self.sleeping = True
        self.alive = True

    def wake_up(self):
        if not self.alive:
            print(f"{self.name} is no longer alive...")
            return
        if not self.sleeping:
            print(f"{self.name} is already awake!")
        else:
            self.sleeping = False
            print(f"{self.name} woke up and is ready to play!")

    def feed(self):
        if not self.alive:
            print(f"{self.name} cannot eat because it has passed away...")
            return
        if self.sleeping:
            print(f"{self.name} is sleeping and cannot eat right now.")
            return
        self.hunger = 0
        print(f"You fed {self.name}. Hunger reset to 0.")

    def play(self):
        if not self.alive:
            print(f"You cannot play with {self.name}, it is no longer alive.")
            return
        if self.sleeping:
            print(f"{self.name} is sleeping! Wake it up first.")
            return
        self.hunger += 1
        self.tiredness += 1
        print(f"You played with {self.name}! (+1 hunger, +1 tiredness)")
        self.check_status()

    def status(self):
        try:
            state = "Sleeping" if self.sleeping else "Awake"
            print(f"--- STATUS ---")
            print(f"Name: {self.name}")
            print(f"Breed: {self.breed}")
            print(f"Hunger: {self.hunger}")
            print(f"Tiredness: {self.tiredness}")
            print(f"State: {state}")
            print(f"Alive: {'Yes' if self.alive else 'No'}")
        except Exception as e:
            print(f"Error showing status: {e}")

    def check_status(self):
        try:
            if self.hunger >= 6:
                self.alive = False
                print(f"{self.name} died of hunger!")
            elif self.hunger == 5:
                print(f"{self.name} is about to die of hunger! Feed it soon!")

            if self.tiredness >= 5:
                self.sleep()
            elif self.tiredness == 4:
                print(f"{self.name} is very tired, it will sleep soon...")
        except Exception as e:
            print(f"Error checking status: {e}")

    def sleep(self):
        if not self.alive:
            print(f"{self.name} cannot sleep, it has passed away.")
            return
        try:
            print(f"{self.name} is sleeping to recover energy...")
            self.sleeping = True
            self.tiredness = 0
            print(f"{self.name} rested well!")
        except Exception as e:
            print(f"Error while sleeping: {e}")
