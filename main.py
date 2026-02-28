import time

print("hi")

def isOdd(n):
    if n % 2 == 1:
        return True
    else:
        return False

def isPowerOf2(n: int):
    return n > 0 and (n & (n - 1)) == 0

def threeXPlus1(s: int, n: int, i: int):
    int(n)
    if n >= s:
        if not isPowerOf2(n):
            if isOdd(n):
                return threeXPlus1(s, int(n*3+1), i+1)
            else:
                return threeXPlus1(s, int(n/2), i+1)
    return i

try:

    with open("number.txt", "r") as f:
        contents = f.read().strip()

    n = int(contents)
    print(n)

    lastTime = time.time()

    maxI = 0

    while True:
        i = threeXPlus1(n, n, 0)
        if (i > maxI):
            maxI = i
            currentTime = time.time() 
            duration = currentTime - lastTime
            print(n)
            print(f"iterations: {i}")
            print(f"time: {duration}")
            lastTime = currentTime

        n = n+2

except KeyboardInterrupt:
    print("\n\n")
    print()
    print(n)
    with open("number.txt", "w") as f:  # "w" = write (replace file)
        f.write(str(n))
