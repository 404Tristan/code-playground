import time

user_time = int(input("Enter seconds: "))
minutes = 0

if user_time > 60:
    minutes = user_time // 60
    seconds = user_time % 60

else:
    minutes = 0
    seconds = user_time % 60
    
for x in range(user_time):

    print(f"{minutes:02}:{seconds:02}")
    time.sleep(1)


    if seconds == 0:
        minutes -= 1
        seconds = 59
    else:
        seconds -= 1

print("Times Up!!!")
