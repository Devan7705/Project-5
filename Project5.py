class Person:
    def create_person(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Person Details:")
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def create_employee(self, name, age, emp_id, salary):
        super().create_person(name, age)
        self.__employee_id = emp_id
        self.__salary = float(salary)

    def set_employee_id(self, emp_id):
        self.__employee_id = emp_id

    def get_employee_id(self):
        return self.__employee_id

    def set_salary(self, salary):
        self.__salary = float(salary)

    def get_salary(self):
        return self.__salary

    def display(self):
        print("Employee Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.__employee_id)
        print("Salary: $", self.__salary)


class Manager(Employee):
    def create_manager(self, name, age, emp_id, salary, department):
        super().create_employee(name, age, emp_id, salary)
        self.department = department

    def display(self):
        print("Manager Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.get_employee_id())
        print("Salary: $", self.get_salary())
        print("Department:", self.department)


person_obj = None
employee_obj = None
manager_obj = None

while True:
    print("\n--- Python OOP Project: Employee Management System ---")
    print("Choose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = int(input("\nEnter your choice: "))

    match choice:
        case 1:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            person_obj = Person()
            person_obj.create_person(name, age)
            print(f"\nPerson created with name: {name} and age: {age}.")

        case 2:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = input("Enter Salary: ")
            employee_obj = Employee()
            employee_obj.create_employee(name, age, emp_id, salary)
            print(f"\nEmployee created with name: {name}, age: {age}, ID: {emp_id}, and salary: ${float(salary)}.")

        case 3:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = input("Enter Salary: ")
            dept = input("Enter Department: ")
            manager_obj = Manager()
            manager_obj.create_manager(name, age, emp_id, salary, dept)
            print(f"\nManager created with name: {name}, age: {age}, ID: {emp_id}, salary: ${float(salary)}, and department: {dept}.")

        case 4:
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")
            sub_choice = int(input("Enter your choice: "))

            match sub_choice:
                case 1:
                    if person_obj:
                        person_obj.display()
                    else:
                        print("No Person data available.")

                case 2:
                    if employee_obj and issubclass(Employee, Person):
                        employee_obj.display()
                    else:
                        print("No Employee data available.")

                case 3:
                    if manager_obj and issubclass(Manager, Employee):
                        manager_obj.display()
                    else:
                        print("No Manager data available.")

        case 5:
            print("\nExiting the system. All resources have been freed.")
            print("Goodbye!")
            break

        case _:
            print("Invalid choice. Try again.")
