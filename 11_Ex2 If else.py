import time
timestamp = int(time.strftime('%H'))
print(timestamp)

if (timestamp>=11.59):
    print("Good Morning")
elif (timestamp<=12 & timestamp>=16.59):
    print("Good Afternoon")
else:
    print("Good Night")

