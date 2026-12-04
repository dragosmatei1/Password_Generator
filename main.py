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

def prompt_bool(message: str, default: bool = True) -> bool:
    hint = "Y/n" if default else "y/N"
    while True:
        choice = input(f"{message} ({hint}): ").strip().lower()
        if not choice:
            return default
        if choice in {"y", "yes"}:
            return True
        if choice in {"n", "no"}:
            return False
        print("Please enter 'y' or 'n'.")


def prompt_non_negative_int(message: str, default: int, min_value: int = 0) -> int:
    while True:
        raw = input(f"{message} [{default}]: ").strip()
        if not raw:
            if default >= min_value:
                return default
        else:
            try:
                value = int(raw)
                if value >= min_value:
                    return value
            except ValueError:
                pass
        print(f"Please enter a number greater than or equal to {min_value}.")


def prompt_password_details() -> list:
    length = prompt_non_negative_int("Please enter a password length", default=16, min_value=1)

    use_lower = prompt_bool("Include lowercase letters?", default=True)
    use_upper = prompt_bool("Include uppercase letters?", default=True)
    use_digits = prompt_bool("Include digits?", default=True)
    use_symbols = prompt_bool("Include special characters?", default=True)

    min_lower = prompt_non_negative_int("Minimum lowercase letters", default=1) if use_lower else 0
    min_upper = prompt_non_negative_int("Minimum uppercase letters", default=1) if use_upper else 0
    min_digits = prompt_non_negative_int("Minimum digits", default=1) if use_digits else 0
    min_symbols = prompt_non_negative_int("Minimum special characters", default=1) if use_symbols else 0

    return [
        length,
        use_lower,
        use_upper,
        use_digits,
        use_symbols,
        min_lower,
        min_upper,
        min_digits,
        min_symbols,
    ]

def main():
    details = prompt_password_details()
    password = generate_password(*details)
    print(f"Generated password: {password}")

    if input("Copy to clipboard? (y/n): ").strip().lower() in {"y", "yes"}:
        if copy_to_clipboard(password):
            print("Copied to clipboard.")
        else:
            print("Couldn't copy to clipboard.")

if __name__ == "__main__":
    main()