 
students = {
   "101": {"Name": "Aman", "Branch": "BCA AI", "Semester": "1", "Marks": [85, 90, 78]},
   "102": {"Name": "Riya", "Branch": "BCA AI", "Semester": "1", "Marks": [92, 88, 95]},
   "103": {"Name": "Karan", "Branch": "BCA AI", "Semester": "1", "Marks": [74, 80, 82]}
}
print("STUDENT INFORMATION MANAGEMENT SYSTEM")
while True:
   print("\nSelect an operation:\n1. View All Students\n2. Search Student by Roll Number\n3. Register New Student\n4. Update Student Details\n5. View Academic Performance\n6. Delete Student Record\n7. Exit")
   choice = input("Enter your choice (1-7): ")
   if choice == "1":
       for roll, s in students.items():
           print(f"Roll No: {roll} | Name: {s['Name']} | Branch: {s['Branch']} | Sem: {s['Semester']} | Marks: {s['Marks']}")
       print("Total Enrolled Students:", len(students))
   elif choice == "2":
       roll = input("Enter Roll Number to search: ")
       s = students.get(roll)
       if s:
           print(f"[FOUND] Record for Roll No {roll}:")
           for key, value in s.items():
               print(f"{key}: {value}")
       else:
           print("[ERROR] Student not found.")
   elif choice == "3":
       roll = input("Enter Roll Number: ")
       if roll in students:
           print("[ERROR] Roll Number already exists.")
           continue
       name = input("Enter Student Name: ")
       branch = input("Enter Branch (e.g. BCA AI): ")
       sem = input("Enter Semester: ")
       marks = [int(input(f"Subject {i}: ")) for i in range(1, 4)]
       if not all(0 <= m <= 100 for m in marks):
           print("[ERROR] Marks must be 0-100.")
           continue
       students[roll] = {"Name": name, "Branch": branch, "Semester": sem, "Marks": marks}
       print(f"[SUCCESS] Student '{name}' (Roll No: {roll}) registered successfully.")
   elif choice == "4":
       roll = input("Enter Roll Number to update: ")
       s = students.get(roll)
       if s:
           print(f"1. Branch: {s['Branch']} | 2. Semester: {s['Semester']}")
           field = input("Choose field to update (1 for Branch, 2 for Semester): ")
           if field in ("1", "2"):
               key = "Branch" if field == "1" else "Semester"
               s[key] = input(f"Enter new {key.lower()}: ")
               print(f"[SUCCESS] {key} updated to '{s[key]}'.")
           else:
               print("[ERROR] Invalid field.")
       else:
           print("[ERROR] Student not found.")
   elif choice == "5":
       roll = input("Enter Roll Number for Academic Performance: ")
       s = students.get(roll)
       if s:
           total = sum(s["Marks"])
           average = total / len(s["Marks"])
           print("ACADEMIC REPORT")
           print(f"Student Name : {s['Name']} (Roll: {roll})")
           print("Subject Marks:", s["Marks"])
           print(f"Total Marks  : {total} / 300")
           print(f"Average Marks: {average:.2f}%")
           print("Final Result :", "PASS" if average >= 40 else "FAIL")
       else:
           print("[ERROR] Student not found.")
   elif choice == "6":
       roll = input("Enter Roll Number to delete: ")
       s = students.pop(roll, None)
       if s:
           print(f"[SUCCESS] Record for '{s['Name']}' (Roll No: {roll}) deleted successfully.")
       else:
           print("[ERROR] Student not found.")
   elif choice == "7":
        print("Goodbye!")
        break
   else:
        print("[ERROR] Invalid choice.")
