"""Task 3: Password Generator using the secure 'secrets' module."""
import secrets
import string


def generate_password(length, use_letters=True, use_numbers=True, use_special=True):
    pools = []
    if use_letters:
        pools.append(string.ascii_lowercase)
        pools.append(string.ascii_uppercase)
    if use_numbers:
        pools.append(string.digits)
    if use_special:
        pools.append("!@#$%^&*()-_=+[]{};:,.<>?")
    if not pools:
        raise ValueError("Select at least one character type.")
    if length < len(pools):
        raise ValueError(f"Length must be at least {len(pools)}.")

    # guarantee at least one character from each selected type
    chars = [secrets.choice(p) for p in pools]
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def ask_yes_no(prompt):
    return input(prompt + " (y/n): ").strip().lower().startswith("y")


def main():
    print("=== Password Generator ===")
    while True:
        try:
            length = int(input("\nEnter password length: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        letters = ask_yes_no("Include letters?")
        numbers = ask_yes_no("Include numbers?")
        special = ask_yes_no("Include special characters?")
        try:
            count = int(input("How many passwords to generate? "))
        except ValueError:
            count = 1
        try:
            for i in range(max(count, 1)):
                print(f"Password {i + 1}: {generate_password(length, letters, numbers, special)}")
        except ValueError as e:
            print("Error:", e)
        if not ask_yes_no("\nGenerate more?"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
