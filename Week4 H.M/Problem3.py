a = 57
b = 22
c = 20
if a==b:
    if b==c:
        print("Equilateral")
    else:
        print("Isosceles")
else:
    if b==c:
        print("Isosceles")
    else:
        if a==c:
            print("Isosceles")
        else:
            print("Scalene")