1.	Project Title : 
Attendance Tracking Logic using Pattern Code in Python. 
 
2.	Problem Statement : 
To design and implement an attendance tracking system using Python that allows the user to mark students as Present or Absent and display attendance summary including total present, total absent, and attendance percentage. 
 
3.	Objective : 
•	To track student attendance using Python 
•	To use loops and conditional statements 
•	To apply dictionary data structure 
•	To calculate attendance percentage 
•	To understand basic logic building 
 
4. Tools Used : 
•	Python 3 
•	VS Code / IDLE 
 
 
5.	Description : 
This project simulates a simple attendance tracking system. 
The user enters the number of students and marks each student as Present (P) or Absent (A). 
The program stores attendance using a dictionary and calculates total present, total absent, and attendance percentage. 
 
6.	Algorithm : 
1.	Start 
2.	Read number of students 
3.	Create empty dictionary for attendance 
4.	Loop through each student 
5.	Read attendance input (P/A) 
6.	If input is P → mark Present 
7.	Else → mark Absent 
8.	Count total Present and Absent 
9.	Calculate attendance percentage 
10.	Display summary 
11.	Stop 
 
7.	Program (Python Code) : 
 
attendance = {} n = int(input("Enter number of students: ")) for i in range(1, n + 1): 
    name = input(f"\nEnter name of student {i}: ")     status = input("Enter attendance (P/A): ").strip().upper()     if status == "P":         attendance[name] = "Present"     elif status == -"A": 
        attendance[name] = "Absent"     else: 
        print("Invalid input! Marking Absent by default.")         attendance[name] = "Absent" print("\n----- Attendance Report -----") 
 
present = 0 absent = 0 
 
for name, status in attendance.items(): 
    print(name, ":", status) 
     
    if status == "Present": 
        present += 1     else: 
        absent += 1 
 
total = present + absent 
 
if total > 0: 
    percentage = (present / total) * 100 else: 
    percentage = 0 
 
print("\nTotal Students :", total) print("Total Present  :", present) print("Total Absent   :", absent) print("Attendance Percentage :", round(percentage, 2), "%") 
 
9.	Result : 
The attendance tracking system successfully records student attendance and calculates attendance percentage correctly. 
 
10.	Conclusion : 
This project demonstrates how Python can be used to build a simple attendance tracking system using loops, conditional statements, and dictionary data structure. 
