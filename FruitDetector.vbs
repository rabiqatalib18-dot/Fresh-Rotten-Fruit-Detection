
Set WshShell = CreateObject("WScript.Shell")

WshShell.CurrentDirectory = "C:\Users\rabiq\OneDrive\Desktop\Fresh_Rotten_Fruit_Backup"

WshShell.Run """C:\Users\rabiq\OneDrive\Desktop\Fresh_Rotten_Fruit_Backup\venv\Scripts\pythonw.exe"" ""C:\Users\rabiq\OneDrive\Desktop\Fresh_Rotten_Fruit_Backup\desktop_app.py""", 0, False
