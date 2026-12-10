import secrets
import string
import streamlit as st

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

def main():
    st.title("Password Generator")

    length = st.slider("Length", min_value=1, max_value=64, value=16)

    c1, c2 = st.columns(2)
    with c1:
        use_lower = st.checkbox("Lowercase (a-z)", value=True)
        min_lower = st.number_input("Min lowercase", min_value=0, max_value=length, value=1, disabled=not use_lower)

        use_digits = st.checkbox("Digits (0-9)", value=True)
        min_digits = st.number_input("Min digits", min_value=0, max_value=length, value=1, disabled=not use_digits)

    with c2:
        use_upper = st.checkbox("Uppercase (A-Z)", value=True)
        min_upper = st.number_input("Min uppercase", min_value=0, max_value=length, value=1, disabled=not use_upper)

        use_symbols = st.checkbox("Symbols (!@#$)", value=True)
        min_symbols = st.number_input("Min symbols", min_value=0, max_value=length, value=1, disabled=not use_symbols)

    if st.button("Generate", type="primary"):
        try:
            pwd = generate_password(
                length, use_lower, use_upper, use_digits, use_symbols,
                int(min_lower), int(min_upper), int(min_digits), int(min_symbols)
            )
            st.code(pwd, language=None)
        except ValueError as e:
            st.error(str(e))

if __name__ == "__main__":
    main()