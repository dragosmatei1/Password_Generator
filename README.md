# Password Generator & Entropy Strength Analyzer

A web-based password generator built with **Python** and **Streamlit** that creates customizable, policy-compliant passwords and evaluates their cryptographic strength using information entropy.

## Features

- **Custom Length Control:** Generates passwords of any exact length specified by the user.
- **Granular Character Constraints:** Enforces user-defined minimum counts for each character category:
  - Lowercase letters (`a-z`)
  - Uppercase letters (`A-Z`)
  - Digits (`0-9`)
  - Special symbols (`!@#$%^&*`, etc.)
- **Input Validation:** Ensures the sum of minimum required characters does not exceed the total target password length.
- **Entropy-Based Strength Evaluation:** Calculates the password's entropy in bits to classify its strength (e.g., Weak, Moderate, Strong, Very Strong).
- **Interactive Web UI:** Clean and responsive interface powered by Streamlit for instant generation and feedback.

## How Strength Is Calculated

Password strength is evaluated using the standard information entropy formula:

$$E = L \times \log_2(N)$$

Where:
- **$E$** = Password entropy (measured in bits)
- **$L$** = Total length of the generated password
- **$N$** = Size of the character pool used (sum of the sizes of active character sets)

Higher bit values indicate exponentially greater resistance to brute-force attacks.

## Tech Stack

- **Language:** Python 3.12
- **Web Framework:** Streamlit

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/dragosmatei1/Password_Generator.git](https://github.com/dragosmatei1/Password_Generator.git)
   cd Password_Generator
