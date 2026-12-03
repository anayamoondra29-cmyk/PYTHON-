class Employee:
     def __init__(self):
        print("Employee created.")

def __del__(self):
        print("Employee deleted")

def create_obj():
     print('making object...')
     obj = Employee()
     print('function end...')
     return obj

print('calling create_obj() function...')
obj = create_obj
print('program end...')
del obj
        
    
