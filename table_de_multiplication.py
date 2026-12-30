def get_user_input(msg: str) -> int:
    while True:
        try:
            number = int(input(msg).strip())
            if 1 <= number <= 10:
                return number
            else:
                print("enter a valid number (1 to 10)")
        except ValueError:
            print("enter a valid number (1 to 10)")

def main():
    user_input = get_user_input("Table de : ")
    for n in range(1, 11):
        print(f"{user_input} x {n} = {user_input * n}")

main()
