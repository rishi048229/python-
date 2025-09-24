marks = {
    "ram": 100,
    "rishi": 85,
    "zubair":67,
    0:"adarsh"
}
print(marks.items()) #returns the items of the dictionary

print(marks.keys())# returns the keys of the dictionary 

print(marks.values())# returns the values of the dictionary

marks.update({"ram": 99, "shyam": 100})
print(marks)

print(marks.get("ram"))

