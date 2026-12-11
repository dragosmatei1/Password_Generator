import math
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

def calculate_entropy(password: str) -> float:
    if not password:
        return 0.0

    pool_size = 0
    if any(c in string.ascii_lowercase for c in password):
        pool_size += len(string.ascii_lowercase)  # 26
    if any(c in string.ascii_uppercase for c in password):
        pool_size += len(string.ascii_uppercase)  # 26
    if any(c in string.digits for c in password):
        pool_size += len(string.digits)  # 10
    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)  # 32

    if pool_size == 0:
        return 0.0

    return len(password) * math.log2(pool_size)

def estimate_crack_time(entropy: float, guesses_per_sec: float = 1e11) -> tuple[str, str, float]:
    if entropy <= 0:
        return "Very weak", "Instant", 0.0

    seconds = (2 ** (entropy - 1)) / guesses_per_sec

    if seconds < 1:
        time_str = "Instant (< 1 second)"
    elif seconds < 60:
        time_str = f"{int(seconds)} seconds"
    elif seconds < 3600:
        time_str = f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        time_str = f"{int(seconds // 3600)} hours"
    elif seconds < 86400 * 365.25:
        time_str = f"{int(seconds // 86400)} days"
    elif seconds < 86400 * 365.25 * 1_000_000:
        years = seconds / (86400 * 365.25)
        time_str = f"{years:,.0f} years"
    else:
        time_str = "Imposible"

    progress = min(entropy / 128.0, 1.0)
    if entropy < 40:
        label = "Very weak"
    elif entropy < 60:
        label = "Weak"
    elif entropy < 80:
        label = "Moderate"
    elif entropy < 120:
        label = "Strong"
    else:
        label = "Very strong"

    return label, time_str, progress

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

            if pwd:
                st.code(pwd, language=None)

                entropy = calculate_entropy(pwd)
                strength_label, crack_time, progress = estimate_crack_time(entropy)

                st.progress(progress, text=f"Security level: **{strength_label}**")

                col1, col2 = st.columns(2)
                col1.metric("Entropy", f"{entropy:.1f} bits")
                col2.metric("Estimated crack time", crack_time)
        except ValueError as e:
            st.error(str(e))

if __name__ == "__main__":
    main()