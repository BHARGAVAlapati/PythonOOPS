# global method , instant method , static method
# instance method

# class method

class student:

    school_name = "Sai High school"

    @classmethod
    def change_schoolName(cls , newSchool):
            cls.school_name =newSchool
    
    @classmethod
    def showSchool_namee(cls):
        
        print("school name is",cls.school_name)
         
s1 = student()
print(s1.school_name)
print(student.school_name)
student.showSchool_namee()
student.change_schoolName("chaitanya school")
student.showSchool_namee()
