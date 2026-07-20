grades = [10 ,20, 30 , 40, 50 , 60, 70, 80, 90, 100]
for grade in grades :
    if grade>=70: 
        print(" excellent")
    elif grade >=60: 
        print("above average")
    elif grade>=50:
        print("average performed")
    elif grade>=40:
        print("beyond average")
    else:
        print("poor performance")

    for grade in grades:
        if grade>=50:
            print("top grades")
            

students = { "alex": 85 , "sam": 92 , "jordan": 78 , "maya": 95, "tom": 60 , "lilly": 88, "noah": 73} 

for name in sorted(students):
 print(name , students[name])

 for marks in sorted(students)[:5]:
  print(marks , students[marks])
 



 products = {"book": 20 , "pen": 30, "socks": 40, "boats": 50, "pencil": 25}
 for name , price in products.items():
    if price >20:
       print(name , price)
    else :
       print("not the one")


 fruits = { "apple": 10, "banana": 30, "green peas": 40 , "mango": 60}
 for name in fruits:
    print(name)
for price in fruits.values(): #built in method 
   print(price)
for name , price in fruits.items():
   print( name , price)
   