class iostring:
    def __init__(self):
        self.str1=''
    def Input(self):
        self.str1=input("enter word: ")
    def display (self):
        print(self.str1.upper())

obj=iostring()
obj.Input()
obj.display()