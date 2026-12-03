def add(a, b):
   return a + b
 
def subtract(a, b):
   return a - b
 
def multiply(a, b):
   return a * b
 
def divide(a, b):
   return a / b if b != 0 else None
 
def modulus(a, b):
   return a % b if b != 0 else None
 
def power(base, exp=2):
   return base ** exp
 
def format_number(n):
   return int(n) if isinstance(n, (int, float)) and n == int(n) else n
 
history = []
operations = {"1": (add, "+"), "2": (subtract, "-"), "3": (multiply, "*"), "4": (divide, "/"), "5": (modulus, "%")}
print("ENTERPRISE MODULAR UTILITY CALCULATOR")
while True:
   print("\nSelect an operation:\n1. Addition (+)\n2. Subtraction (-)\n3. Multiplication (*)\n4. Division (/)\n5. Modulus / Remainder (%)\n6. Power / Exponentiation (Default: Square)\n7. View Calculation History\n8. Exit")
   choice = input("Enter your choice (1-8): ")
   if choice in operations:
       a = float(input("Enter first number: "))
       b = float(input("Enter second number: "))
       func, symbol = operations[choice]
       result = func(a, b)
   elif choice == "6":
       a = float(input("Enter base: "))
       exponent = input("Enter exponent (press Enter for 2): ")
       b = float(exponent) if exponent else 2
       result = power(a, b) if exponent else power(a)
       symbol = "**"
   elif choice == "7":
       print("--- Calculation History ---")
       if not history:
           print("No calculations yet.")
       for i, record in enumerate(history, 1):
           print(f"{i}. {record}")
       continue
   elif choice == "8":
       print("Goodbye!")
       break
   else:
       print("[ERROR] Invalid choice.")
       continue
   if result is None:
   print("[ERROR] Division or modulus by zero is not allowed.")
   else:
       record = f"{format_number(a)} {symbol} {format_number(b)} = {format_number(result)}"
       history.append(record)
       print("[RESULT]", record)
