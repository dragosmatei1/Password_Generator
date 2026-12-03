import secrets
import string

ALPHABET = string.ascii_letters + string.digits

def generate_password(length: int) -> str:
    if not isinstance(length, int):
        raise TypeError("Password length must be an integer.")

    return "".join(secrets.choice(ALPHABET) for _ in range(length))

def prompt_password_length() -> int:
    while True:
        value = input("Please enter a password length: ").strip()
        try:
            length = int(value)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if length < 4:
            print("Password length must be greater than or equal to 4.")
            continue

        return length

def main():
    length = prompt_password_length()
    password = generate_password(length)
    print(f"Generated password: {password}")

if __name__ == "__main__":
    main()