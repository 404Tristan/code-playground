import time

user_time = int(input("Enter seconds: "))

if user_time > 86400:
    raise ValueError("It only accept not more than 86,400 seconds")


for x in range(user_time, 0, -1):
    seconds = x % 60
    minutes = (x // 60) % 60
    hours = x // 3600

    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("Times Up!!!")
