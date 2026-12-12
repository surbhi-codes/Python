# Write a program to read the radius of a circle and print its area and circumference.
import math

radius = float(input("Enter the radius of the circle: "))

if radius < 0:
    print("Radius cannot be negative.")
else:
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius

    print(f"Area: {area:.2f}")
    print(f"Circumference: {circumference:.2f}")
