username = input("Enter your username: ")
password = input("Enter your password: ")

length = len(password) >= 8
digit = any(ch in "0123456789" for ch in password)
uppercase = any(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in password)

print("=" * 40)
print("PASSWORD VALIDATION REPORT")
print("=" * 40)

print("Username:", username)
print("Password:", "*" * len(password))

print("\n--- Validation Rules ---")

print("[PASS]" if length else "[FAIL]",
      f"Minimum 8 characters ({len(password)} characters)")

print("[PASS]" if digit else "[FAIL]",
      "At least one digit")

print("[PASS]" if uppercase else "[FAIL]",
      "At least one uppercase letter")

print("\n--- Result ---")

if length and digit and uppercase:
    print("Password is VALID!")
    print(f"Account created successfully for {username}!")
else:
    print("Password is INVALID!")

print("=" * 40)