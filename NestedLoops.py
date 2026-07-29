# Nested loops: Loop within another loop
for x in range(1,10):
    print(x, end=" ")
print()
# wana repeat above code for 3 times
for x in range(3):
    for y in range(1,10):
         print(y, end="")

    print()


# How to draw rectangle
rows=int(input("Enter number of rows: "))
columns=int(input("Enter number of columns: "))
symbol=input("Enter a symbol to use: ")


for x in range (rows):
    for y in range (columns):
        print(symbol, end="")
    print()

