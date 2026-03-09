def constant_example():
    print("Hello, World!")
    return 42

def linear_example(n):
    total = 0
    for i in range(n):
        total += i
    return total

def quadratic_example(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(i * j)
        matrix.append(row)
    return matrix

def logarithmic_example(n):
    if n <= 1:
        return n
    return logarithmic_example(n // 2)

if __name__ == "__main__":
    # This sample code contains various complexity patterns
    constant_example()
    linear_example(10)
    quadratic_example(5)
    logarithmic_example(16)
