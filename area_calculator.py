import math

def area_triangle(base, height):
    area_t = 0.5 * base * height
    return area_t

def area_square(side):
    area_s = side**2
    return area_s

def area_rectangle(length, width):
    area_r = length * width
    return area_r

def area_circle(radius):
    area_c = math.pi * radius * radius
    return area_c

print("                      Area Calculator                       ")
print("------------------------------------------------------------")
print("\n1. Triangle")
print("2. Square")
print("3. Rectangle")
print("4. Circle")

choice = int(input("Enter your choice (1–4): "))

if choice == 1:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print("Area of Triangle is:", area_triangle(b, h))

elif choice == 2:
    s = float(input("Enter side of square: "))
    print("Area of Square is:", area_square(s))

elif choice == 3:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print("Area of Rectangle is:", area_rectangle(l, w))

elif choice == 4:
    r = float(input("Enter radius of circle: "))
    print("Area of Circle is:", area_circle(r))

else:
    print("Invalid choice! Please enter a number between 1 and 4.")
