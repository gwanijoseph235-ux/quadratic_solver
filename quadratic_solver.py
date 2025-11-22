import math

def solve_quadratic(a, b, c):
    # Calculate the discriminant
    d = b**2 - 4*a*c
    
    # Check if the equation has real solutions
    if d < 0:
        return "No real solutions"
    elif d == 0:
        x = -b / (2*a)
        return f"One solution: x = {x}"
    else:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        return f"Two solutions: x1 = {x1}, x2 = {x2}"

# Example usage
a = 1
b = -4
c = -5
print(solve_quadratic(a, b, c))