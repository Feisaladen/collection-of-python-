#def square(a):
    #return a**a

#print(square(2))

def  grade(mark):
    if mark>=70:
        return "A"
    elif mark>=60:
        return "B"
    elif mark>=50:
        return "C"
    else :
        return "F"
    
    print(grade(70))

    
 
def average(numbers):
     return sum(numbers) / len(numbers)
numbers =  [ 1 , 2 ,3 ,4 ,5,6 ]
print(average(numbers))


def bmi(weight, height):
    return weight /(height)**2
print(bmi(70, 1.75))


students = { "names": ["abdi" , "abdul" , "ali"]}
def show_studentsname(data):
    print(data["names"])
  
    show_studentsname(students)
   
# args function  is used to pass many args  to a function 
def whats_your_name(*names):
    return names 

print(whats_your_name("abdi ", "abdul" , "ali"))  



