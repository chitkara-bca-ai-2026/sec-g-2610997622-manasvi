def calculate_results(marks):
   total = sum(marks)
   average = total / len(marks)
   return total, average
 
def display_student(roll, student):
   total, average = calculate_results(student["Marks"])
   print(f"Roll No: {roll} | Name: {student['Name']:<10} | Marks: {student['Marks']} | Total: {total} | Average: {average:.2f}%")
 
def add_student(records, roll, name, marks):
   if roll in records:
       print("[ERROR] Roll Number already exists.")
   else:
       records[roll] = {"Name": name, "Marks": marks}
       print(f"[SUCCESS] Student {name} added.")
 
students = {"101": {"Name": "Aman", "Marks": [85, 90, 78]},
           "102": {"Name": "Riya", "Marks": [92, 88, 95]},
           "103": {"Name": "Karan", "Marks": [74, 80, 82]}}
print("STUDENT RECORDS MANAGEMENT SYSTEM")
while True:
   print("\nSelect an operation:\n1. Display All Students\n2. Add New Student\n3. Search Student\n4. Exit")
   choice = input("Enter choice (1-4): ")
   if choice == "1":
       print("--- All Student Records ---")
       for roll, student in students.items():
           display_student(roll, student)
       print("Total Students:", len(students))
   elif choice == "2":
       roll = input("Enter Roll Number: ")
       name = input("Enter Name: ")
       marks = [int(input(f"Subject {i}: ")) for i in range(1, 4)]
       if all(0 <= m <= 100 for m in marks):
           add_student(students, roll, name, marks)
       else:
           print("[ERROR] Invalid marks.")
   elif choice == "3":
       roll = input("Enter Roll Number to search: ")
       student = students.get(roll)
       if student:
           display_student(roll, student)
       else:
           print("[ERROR] Student not found.")
   elif choice == "4":
       print("Goodbye!")
       break
   else:
       print("[ERROR] Invalid choice.")