exp = input("Expression: ")
exp = exp.strip()

x, z, y = exp.split(" ")
x = float(x)
y = float(y)

if z == "+":
    r = x + y
    r = float(r)
    print(round(r, 2))

elif z == "-":
    r = x - y
    r = float(r)
    print(round(r, 2))

elif z == "*":
    r = x * y
    r = float(r)
    print(round(r, 2))

else:
    r = x / y
    r = float(r)
    print(round(r, 2))
