class students:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks

    def calcutate_grades(self):
        if self.marks >90:
            return "A"
        elif self.marks >70:
            return "B"
        elif self.marks>50:
            return"C"
        elif self.marks>40:
            return"D"
        else:
            return "Fail"

    def display(self):
        print("Student name:",self.name)
        print("Roll no:",self.rollno)
        print("Marks:",self.marks)
        print("Grade",self.calcutate_grades())

s1=students("Nayan",1,998)
s1.display()