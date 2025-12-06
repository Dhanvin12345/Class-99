a = 5
print("type of", type(a))
b = 2.4
print("type of", type(b))
c = "coding"
print("type of", type(c))
d = True
print("type of", type(d))


a = str(a)
print(a)
print("Data type of a is", type(a))
b = int(b)
print(b)
print("Data type of b is", type(b))
c = bool(c)
print(c)
print("data type of c is", type(c))


text = str(input("Enter a string: "))
revText = text[::-1]
text = revText

print("Reverse of given string is:")
print(text)