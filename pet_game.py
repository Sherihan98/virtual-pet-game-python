import time
import random

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5    # 0 is full, 10 is starving
        self.happiness = 5 # 0 is sad, 10 is thrilled
    
    def feed(self):
        if self.hunger > 0:
            self.hunger -= 1
            print(f"you fed {self.name}. Yum!")
        else:
            print(f"{self.name} is full and doesn't want more food.") 

    def play (self):
        if self.happiness < 10:
            self.happiness += 1
            print(f"you played with {self.name}. They look so happy!") 
        else:
            print(f"{self.name} is already super happy!") 

    def wait(self):
        self.hunger += 1
        self.happiness -= 1

    def status(self):
        print(f"\n{self.name}'s Stats:") 
        print(f"Hunger: {self.hunger}/10") 
        print(f"Happiness: {self.happiness}/10") 

    def is_alive(self):
        return self.hunger < 10 and self.happiness > 0

# Game start
print("welcome to Terminal Pet!") 
name = input("What do you want to name your pet? ") 
pet = Pet(name) 
print(f"Great! You've adopted {pet.name}. Take good care of them!") 

while pet.is_alive():
    pet.status()
    print("\nWhat do you want to do?")
    print("1. Feed")
    print("2. Play")
    print("3. Do nothing")

    choice = input("> ")
    if choice == "1":
        pet.feed()
    elif choice == "2":
        pet.play()
    elif choice == "3":
        print("You let time pass...")
    else:
        print("Invalid choice.")

    pet.wait()
    time.sleep(1)

print(f"\nOh no! {pet.name} is no longer with us. Take better care next time!")
