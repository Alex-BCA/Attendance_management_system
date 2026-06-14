students=[]
attendance=[]
def add():
    print("Add student:")
    student=input("Enter student name:")
    students.append(student)
def mark():
    print("Mark attendence:")
    for i in range(len(students)):
        mark=input(str(i+1)+"."+students[i]+"- (present/absent):")
        attendance.append(mark)
def view():
    print("view attendence:")
    for i in range(len(students)):
        print(i+1,students[i],"-",attendance[i])
def search():
    print("Search student:")
    student=input("Enter student name:")
    if student in students:
        print("Student found!")
    else:
        print("Student not found!")
def Exit():
    print("Thank you!")
print("1.Add student")
print("2.Mark attendance")
print("3.View attendance")
print("4.Search student")
print("5.Exit")
while True:
    choice=input("Enter your choice:")
    if choice=="1":
        add()
    elif choice=="2":
        mark()
    elif choice=="3":
        view()
    elif choice=="4":
        search()
    elif choice=="5":
        Exit()
        break
    else:
        print("In-valid syntax")
