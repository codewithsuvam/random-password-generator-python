"""
Random Password Generator
DecodeLabs Industrial Training Kit - Project 3
Batch: 2026
"""

import string
import secrets
import math


def get_password_length():
    """Phase 1: Input validation - Get and validate password length from user."""
    while True:
        try:
            length = int(input("\nEnter desired password length (minimum 8): "))
            if length < 8:
                print("  [!] Password must be at least 8 characters for basic security.")
                print("      NIST 2024 recommends a minimum of 15 characters.")
            else:
                return length
        except ValueError:
            print("  [!] Invalid input. Please enter a whole number.")


def build_character_pool(use_symbols=True):
    """Phase 2: Build character pool using the string module."""
    pool = string.ascii_letters + string.digits
    if use_symbols:
        pool += string.punctuation
    return pool


def generate_password(length, character_pool):
    """
    Phase 2: Core transformation engine.
    Uses secrets.choice() instead of random.choice() for
    cryptographically secure randomness (OS-level entropy).
    Uses ''.join() list pattern for O(N) memory efficiency
    instead of string concatenation which is O(N^2).
    """
    password_chars = [secrets.choice(character_pool) for _ in range(length)]
    return ''.join(password_chars)


def calculate_entropy(length, pool_size):
    """
    Phase 3: Mathematical provision of security.
    Formula: E = L x log2(R)
    E = Entropy (bits), L = Length, R = Character pool size
    """
    return length * math.log2(pool_size)


def get_strength_label(entropy):
    """Rate password strength based on entropy bits."""
    if entropy < 28:
        return "Very Weak", "X"
    elif entropy < 36:
        return "Weak", "!"
    elif entropy < 60:
        return "Moderate", "~"
    elif entropy < 80:
        return "Strong", "+"
    else:
        return "Very Strong (Enterprise Grade)", "*"


def display_results(password, entropy, pool_size):
    """Phase 3: Output delivery with security report."""
    strength_label, icon = get_strength_label(entropy)

    print("\n" + "=" * 55)
    print("         GENERATED PASSWORD")
    print("=" * 55)
    print(f"  Password : {password}")
    print(f"  Length   : {len(password)} characters")
    print("-" * 55)
    print("         SECURITY REPORT")
    print("-" * 55)
    print(f"  Character Pool Size : {pool_size}")
    print(f"  Entropy             : {entropy:.2f} bits")
    print(f"  Strength            : [{icon}] {strength_label}")
    print("=" * 55)

    if entropy < 60:
        print("\n  [!] NIST 2024 Advisory: Consider a longer password")
        print("      (15+ characters) for high-security contexts.")
    else:
        print("\n  [✓] This password meets NIST 2024 enterprise standards.")


def main():
    print("=" * 55)
    print("   DECODELABS - Random Password Generator")
    print("   Project 3 | Batch 2026")
    print("=" * 55)

    # Phase 1: Input
    length = get_password_length()

    # Ask about symbols
    sym_input = input("\nInclude special symbols? (@, #, $, etc.) [Y/n]: ").strip().lower()
    use_symbols = sym_input != 'n'

    # Phase 2: Process
    pool = build_character_pool(use_symbols)
    password = generate_password(length, pool)

    # Phase 3: Output + Entropy validation
    entropy = calculate_entropy(length, len(pool))
    display_results(password, entropy, len(pool))

    # Option to generate another
    while True:
        again = input("\nGenerate another password? [Y/n]: ").strip().lower()
        if again == 'n':
            print("\n  Exiting. Stay secure!\n")
            break
        password = generate_password(length, pool)
        entropy = calculate_entropy(length, len(pool))
        display_results(password, entropy, len(pool))


if __name__ == "__main__":
    main()
