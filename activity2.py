class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructor initialised, deleting employee from existence")
def createOBJ():
    print("making object")
    obj=employee()
    print("end of fun")
    return obj

print("calling thine create")
obj=createOBJ()
print("it's all over")





class fruit:
    def __del__(self):
        print("fruit has been dematerialised into atoms")

obj2=fruit()