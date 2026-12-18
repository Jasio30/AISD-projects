import random

def save_data(c, n):
    file = open("dane.txt", "w")
    file.write(str(c) + "\n")
    file.write(str(n) + "\n")
    
    for i in range(n):
        weight = random.randint(1, 20)
        value = random.randint(1, 100)
        file.write(str(value) + " " + str(weight) + "\n")
        
    file.close()

def read_data():
    file = open("dane.txt", "r")
    lines = file.readlines()
    file.close()
    
    c = int(lines[0])
    n = int(lines[1])
    
    weights = []
    values = []
    
    for i in range(2, 2 + n):
        parts = lines[i].split()
        values.append(int(parts[0]))
        weights.append(int(parts[1]))
        
    return c, n, weights, values
