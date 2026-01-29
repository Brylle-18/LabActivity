class Student:
    def __init__(self, name, course, age):
        self.name = name
        self.course = course
        self.age = age

    def getStudentName(self):
        return self.name
    
    def getCourse(self):
        return self.course
    
    def getAge(self):
        return self.age
    
    def setStudentName(self, name):
        self.name = name
    
    def setCourse(self, course):
        self.course = course
    
    def setAge(self, age):
        self.age = age
    
    def displayStudentInfo(self):
        print(f"Student Name: {self.getStudentName()}")
        print(f"Course Program: {self.getCourse()}")
        print(f"Age: {self.getAge()}")


def displayMenu():
    print("\n=== Student Information System Menu ===")
    print("1. Create/Update Student Information")
    print("2. Display Student Information")
    print("3. Update Student Name")
    print("4. Update Student Course")
    print("5. Update Student Age")
    print("6. Exit")


if __name__ == "__main__":
    student = None
    
    while True:
        try:
            displayMenu()
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == "1":
                # Create or update student information
                try:
                    name = input("Enter student name: ").strip()
                    course = input("Enter course program: ").strip()
                    age = int(input("Enter student age: "))
                    
                    if not name or not course:
                        print("Error: Name and course cannot be empty!\n")
                        continue
                    
                    if age < 0 or age > 120:
                        print("Error: Please enter a valid age (0-120)!\n")
                        continue
                    
                    student = Student(name, course, age)
                    print("Student information created successfully!\n")
                    
                except ValueError:
                    print("Error: Age must be a valid number!\n")
            
            elif choice == "2":
                # Display student information
                if student is not None:
                    print("\n=== Student Information ===\n")
                    student.displayStudentInfo()
                    print()
                else:
                    print("Error: No student information available. Please create a student first!\n")
            
            elif choice == "3":
                # Update student name
                if student is not None:
                    try:
                        new_name = input("Enter new student name: ").strip()
                        if not new_name:
                            print("Error: Name cannot be empty!\n")
                            continue
                        student.setStudentName(new_name)
                        print("Student name updated successfully!\n")
                    except Exception as e:
                        print(f"Error: {e}\n")
                else:
                    print("Error: No student information available. Please create a student first!\n")
            
            elif choice == "4":
                # Update student course
                if student is not None:
                    try:
                        new_course = input("Enter new course program: ").strip()
                        if not new_course:
                            print("Error: Course cannot be empty!\n")
                            continue
                        student.setCourse(new_course)
                        print("Student course updated successfully!\n")
                    except Exception as e:
                        print(f"Error: {e}\n")
                else:
                    print("Error: No student information available. Please create a student first!\n")
            
            elif choice == "5":
                # Update student age
                if student is not None:
                    try:
                        new_age = int(input("Enter new student age: "))
                        if new_age < 0 or new_age > 120:
                            print("Error: Please enter a valid age (0-120)!\n")
                            continue
                        student.setAge(new_age)
                        print("Student age updated successfully!\n")
                    except ValueError:
                        print("Error: Age must be a valid number!\n")
                else:
                    print("Error: No student information available. Please create a student first!\n")
            
            elif choice == "6":
                print("Thank you for using Student Information System. Goodbye!\n")
                break
            
            else:
                print("Error: Invalid choice. Please enter a number between 1 and 6!\n")
        
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")