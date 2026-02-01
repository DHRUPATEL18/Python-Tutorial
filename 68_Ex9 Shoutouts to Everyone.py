import win32com.client

speaker = win32com.client.Dispatch("SAPI.SpVoice")
List_of_Names = ["Dhru", "DP", "Patel"]

for i in List_of_Names:
    speaker.speak(f"Hello, {i} Shout out to you Brother !!")
