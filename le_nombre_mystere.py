def get_user_input():
    while True:
        try:
            return int(input("Ton nombre : "))
        except ValueError:
            print("Enter a valid number!")

def main():
    steps = 0
    while True:
        steps += 1
        user_choice = get_user_input()
        if user_choice > 37:
            print("Trop grand")
        elif user_choice < 37:
            print("Trop petit")
        else:
            print(f"Bravo, trouvé en {steps} essais")
            break

main()
