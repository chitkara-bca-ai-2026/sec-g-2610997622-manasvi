def factorial(n):
   if n <= 1:
       return 1
   return n * factorial(n - 1)
 
def fibonacci(n):
   if n == 0:
       return 0
   if n == 1:
       return 1
   return fibonacci(n - 1) + fibonacci(n - 2)
 
print("MATHEMATICS LEARNING TOOL")
while True:
   print("\nSelect an operation:\n1. Calculate Factorial\n2. Generate Fibonacci Series\n3. Exit")
   choice = input("Enter choice (1-3): ")
   if choice == "1":
       n = int(input("Enter a non-negative integer: "))
       if n < 0:
           print("[ERROR] Number must be non-negative.")
       elif n > 900:
           print("[ERROR] Number too large for this recursive example.")
       else:
           print(f"Factorial of {n} = {factorial(n)}")
   elif choice == "2":
       terms = int(input("Enter number of terms: "))
       if not 0 <= terms <= 35:
           print("[ERROR] Enter between 0 and 35 terms for this recursive example.")
       else:
           series = [fibonacci(i) for i in range(terms)]
           print("Fibonacci Series:", series)
   elif choice == "3":
       print("Goodbye!")
       break
   else:
       print("[ERROR] Invalid choice.")