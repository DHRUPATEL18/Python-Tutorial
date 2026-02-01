import time
from win10toast import ToastNotifier

Toaster = ToastNotifier()

Tittle = "Drink Water"
msg = "Now time to \"Drink A Water\""

for i in range(0, 10):
    time.sleep(10)
    Toaster.show_toast(Tittle, msg, duration=int(10), threaded=True)
