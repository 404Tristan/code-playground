# nested loop exercise only
rows = int(input("Enter Number of rows: "))
columns = int(input("Enter Number of columns: "))
symbol = input("Enter a symbol to use: ")

for row in range(rows):
    for column in range(columns):
        print(symbol, end="")
    print()