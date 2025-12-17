#that allows you to do that decide during run time what particular instance create


from abc import ABC, abstractmethod

class IPerson(ABC):

    @abstractmethod
    def person_method(self):
        pass

class Student(IPerson):
    def person_method(self):
        print("I am a student")

class Teacher(IPerson):
    def person_method(self):
        print("I am a teacher")

class PersonFactory:

    @staticmethod
    def build_person(person_type):
        if person_type == "Student":
            return Student()
        elif person_type == "Teacher":
            return Teacher()
        else:
            raise ValueError("Invalid Type")

if __name__ == "__main__":
    choice = input("Enter Student or Teacher: ")
    person = PersonFactory.build_person(choice)
    person.person_method()
