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

#nested loops 
boys = ["rugby" , "soccer"]
wins = [10, 20 , 30]

for win in wins:
 for boy in boys:
     print(boy, win)

 pupils = ["abdi" , "ali", "hamdi"]
 scores = [20, 30, 40] 
 for pupil in pupils:
     for score in scores:
        print(pupil , score) #nested loop goes through pupils and scores and gives every combination of pupils - scores 

        #but if i wanted one-by one pairing i would use zip
for pupil , score in zip(pupils, scores):
    print(pupil , score)

sizes = ["s", "m", "l" ]
colors= ["red", "blue", "green"]
for size in sizes:
    print(size)
    for color in colors:
        print(color)
    for size , color in zip(sizes, colors):
        print(size, color)

        # how nested loops works 
        # u have two list 
        # firsy outer loop goes through the first list and grabs the first element 
        # then the inner loop runs complete cycle all the way through giving values needed 
        # then outer loops run and grabs second element in first list 
        # then the inner loop runs a full cycle and gives value needed 
        # this continues untill the is no values left to give 

        # the more loops u nest the faster the total number of iteration multiplies - it can explode quickly 