import time

user_time = int(input("Enter seconds: "))

for x in range(user_time, 0, -1):
    seconds = x % 60
    minutes = x // 60

    print(f"{minutes:02}:{seconds:02}")
    time.sleep(1)

print("Times Up!!!")
