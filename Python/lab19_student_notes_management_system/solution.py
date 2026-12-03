 
import os
 
def write_notes(filename, content):
   with open(filename, "w", encoding="utf-8") as f:
       f.write(content)
   print("[SUCCESS] Notes saved successfully.")
 
def read_notes(filename):
   if os.path.exists(filename):
       with open(filename, "r", encoding="utf-8") as f:
           return f.read()
   return "No notes file exists yet."
 
filename = os.path.join(os.path.dirname(__file__), "notes.txt")
print("STUDENT NOTES MANAGEMENT SYSTEM")
while True:
   print("\nSelect an operation:\n1. Write / Save Notes\n2. View Saved Notes\n3. Exit")
   choice = input("Enter choice (1-3): ")
   if choice == "1":
       content = input("Enter your notes: ")
       write_notes(filename, content)
   elif choice == "2":
       print("--- Saved Notes ---")
       print(read_notes(filename))
   elif choice == "3":
       print("Goodbye!")
       break
   else:
       print("[ERROR] Invalid choice.")