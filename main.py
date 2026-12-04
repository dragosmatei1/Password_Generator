import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{}|;:,.<>?"

def generate_password(length: int,
                      use_lower: bool = True,
                      use_upper: bool = True,
                      use_digits: bool = True,
                      use_symbols: bool = True,
                      min_lower: int = 1,
                      min_upper: int = 1,
                      min_digits: int = 1,
                      min_symbols: int = 1) -> str:
    if not use_lower:
        min_lower = 0
    if not use_upper:
        min_upper = 0
    if not use_digits:
        min_digits = 0
    if not use_symbols:
        min_symbols = 0
    required_total = min_lower + min_upper + min_digits + min_symbols
    if length < required_total:
        raise ValueError(f"The current length {length} is less than required length {required_total}!")

    chars: list[str] = []
    pool = ""
    if use_lower:
        pool += LOWER
        chars.extend(secrets.choice(LOWER) for _ in range(min_lower))
    if use_upper:
        pool += UPPER
        chars.extend(secrets.choice(UPPER) for _ in range(min_upper))
    if use_digits:
        pool += DIGITS
        chars.extend(secrets.choice(DIGITS) for _ in range(min_digits))
    if use_symbols:
        pool += SYMBOLS
        chars.extend(secrets.choice(SYMBOLS) for _ in range(min_symbols))

    if not pool:
        raise ValueError("At least one category must be activated.")

    for _ in range(length - len(chars)):
        chars.append(secrets.choice(pool))
    secrets.SystemRandom().shuffle(chars)

    return "".join(chars)

def copy_to_clipboard(text: str) -> bool:
    try:
        import pyperclip

        pyperclip.copy(text)
        return True
    except Exception as exc:
        print(f"[debug pyperclip]: {exc}")

    try:
        import tkinter as tk

        root = tk.Tk()
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        root.after(100, root.destroy)
        root.mainloop()
        return True
    except Exception as exc:
        print(f"[debug tkinter]: {exc}")
        return False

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
    password = generate_password(length, False, False, True, True)
    print(f"Generated password: {password}")
    if input("Copy to clipboard? (y/n): ").strip().lower() in {"y", "yes"}:
        if copy_to_clipboard(password):
            print("Copied to clipboard.")
        else:
            print("Couldn't copy to clipboard.")

if __name__ == "__main__":
    main()