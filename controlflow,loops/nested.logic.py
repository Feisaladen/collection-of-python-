students = { "alex": 92 ,  "sam": 78 , "jordan": 45 , "maya" : 88, "tom": 55, "lily": 65, "noah": 30}
for name , value in students.items():
    print(name , value)

for name in students:
    mark = students[name]
if mark >= 70:
    print("name", "A")
elif mark>=70:
    print("name", "b")
else :
    print(name , "f")

 