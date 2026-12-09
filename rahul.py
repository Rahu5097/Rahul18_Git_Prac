import random

def main():
    name = "Rahul"
    greetings = ["Hello", "Namaste", "Hey", "Hi there", "Howdy"]
    print(f"{random.choice(greetings)}, {name}!")
    print(f"Your lucky number today is {random.randint(1, 100)}.")

if __name__ == "__main__":
    main()
