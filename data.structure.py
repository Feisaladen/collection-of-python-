groceries = [ "milk", "eggs" , "bread", "butter", "cheese", "juice"]
print(groceries[0])
print(groceries[-1])
print(groceries[-5 : 2])
groceries.append("chocolete")
print(groceries)
groceries.insert(2, "flour")
print(groceries)
print(groceries.remove("milk"))
print(groceries.pop(1))
print(len(groceries))

items = [ "shoes", "pen", "apple" ,"book"]
  # length
items.sort()


books = ["think big", "building java", "canon", "time x", "brain drain" , "james"]
print(books[ 0: 4])  #slicing 

numbers = [1 ,2, 3, 4, 5, 6, 7]
print = (numbers.count(2))


temp = 26
scores = [100, 23, 45, 78,]
scores.extend([temp])
print(scores)
