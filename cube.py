def cube(n):
    return n**3

def by3(n):
    if n%3==0:
        return cube(n)
    else:
        return False
n=int(input("Enter a number: "))
print("Cube of the number is: ",by3(n))
print("ONLY DIVISIBLE BY 3 CUBES ARE CONSIDERED!")

