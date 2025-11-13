# Parallel version placeholder

from multiprocessing import Pool

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def dot(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))

if __name__ == "__main__":
    a = list(map(int, input("Enter vector A: ").split()))
    b = list(map(int, input("Enter vector B: ").split()))
    dot_product = dot(a, b)
    print("NEW Dot product (parallel version):", dot_product)


printf("parallel method")

printf("this line is not committed yet")
