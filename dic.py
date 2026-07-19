book = { "title": "dune", "author": "frank herbert", "year": 1985}
print(book["title"])
book ["genre"] = "sci-fi" #adding a new key value pair

del book ["author"]
print("title" in book)

for key , value in book.items():
    print(key, value) 
awards = {"oscar": 1989, "best pictures":  1995, "best director": 2001}
awards.update({"best actor": 2009})
del awards["best director"]
 
shows = { "horror": "it", "sci-fi": "star wars", "comedy": "the family guy" }
shows.update({ "action": "terminator"})

print(shows)
print(shows.keys()) #method to callkeys
print(shows.values()) #method to call  values 

for key , value in shows.items():
    print(key,value)

patients = { "name": "john", "age": 15, "blood type" : "b+"}
for values in patients.values():
    print(value)
    patients = { "name": "john", "age": 15, "blood type" : "b+"}
del patients ["age"]
for values in patients.values():
    print(values) 
    sorted_keys = sorted(patients.keys())