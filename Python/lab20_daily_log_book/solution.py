 
import os
 
def append_entry(filename, entry):
   with open(filename, "a", encoding="utf-8") as f:
       f.write(entry + "\n")
   print("[SUCCESS] Log entry added.")
 
def display_log(filename):
   with open(filename, "r", encoding="utf-8") as f:
       entries = f.readlines()
   print("--- Complete Log ---")
   for i, entry in enumerate(entries, 1):
       print(f"{i}. {entry.rstrip()}")
   print("Total Entries:", len(entries))
 
filename = os.path.join(os.path.dirname(__file__), "daily_log.txt")
if not os.path.exists(filename):
   with open(filename, "w", encoding="utf-8") as f:
       f.write("09:00 - Office opened.\n10:00 - Team meeting completed.\n")
print("OFFICE DAILY LOG BOOK")
while True:
   print("\nSelect an operation:\n1. Add Log Entry\n2. Display Complete Log\n3. Exit")
   choice = input("Enter choice (1-3): ")
   if choice == "1":
       append_entry(filename, input("Enter log message: "))
   elif choice == "2":
       display_log(filename)
   elif choice == "3":
       print("Goodbye!")
       break
   else:
       print("[ERROR] Invalid choice.")