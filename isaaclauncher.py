import tkinter as tk
import os
import subprocess
from tkinter import filedialog
#usual path for option ini file
isaacpath = os.path.join(os.path.expanduser('~'), 'Documents', 'My Games', "Binding of Isaac Repentance+", 'options.ini')
#screen setup
root = tk.Tk()
root.geometry("300x300")
root.title('Isaac Launcher')
#variabel for textbox
checkdebug  = tk.BooleanVar()
#select path
def selectpath():
    global isaacpath
    isaacpath = filedialog.askopenfilename(title="Select a File")
    return isaacpath
#finds which index somthing is
def indexfinder(string):
    index = 0
    for line in file:
        if string in line:
            return index
        index += 1
#read and grab contents of option.ini fil
with open(isaacpath, 'r') as f:
    file = f.readlines()


def launchmods():
    if 'options.ini' not in isaacpath:
        temp_label = tk.Label(root, text="this isn't the option.ini file", fg='red')
        temp_label.pack()
        root.after(2000, temp_label.destroy)
        return
    file[indexfinder('EnableMods')] = 'EnableMods=1\n'

    if checkdebug.get():
        file[indexfinder('EnableDebugConsole')] = 'EnableDebugConsole=1\n'
    else:
        file[indexfinder('EnableDebugConsole')] = 'EnableDebugConsole=0\n'
    with open(isaacpath, 'w') as f:
        f.writelines(file)

    steam_url = "steam://rungameid/250900"
    subprocess.Popen(["cmd", "/c", "start", steam_url], shell=True)
    root.destroy()

def launchnomod():
    #check if file exist
    if 'options.ini' not in isaacpath:
        temp_label = tk.Label(root, text="this isn't the option.ini file", fg='red')
        temp_label.pack()
        root.after(2000, temp_label.destroy)
        return
    #sets it to mods off
    file[indexfinder('EnableMods')] = 'EnableMods=0\n'
    #check if enable console ticked

    if checkdebug.get():
        file[indexfinder('EnableDebugConsole')] = 'EnableDebugConsole=1\n'
    else:
        file[indexfinder('EnableDebugConsole')] = 'EnableDebugConsole=0\n'

    with open(isaacpath, 'w') as f:
        f.writelines(file)

    #runs game, grabbed from https://stackoverflow.com/questions/78966575/how-to-run-steam-games-with-launch-parameters-in-python
    steam_url = "steam://rungameid/250900"
    subprocess.Popen(["cmd", "/c", "start", steam_url], shell=True)
    root.destroy()

#grab dir for option ini
getdir = tk.Button(root, text='select where the options.ini file is', command=selectpath)
getdir.pack()

#launch mod button
launchmod = tk.Button(root, text="Launch with Mods", command=launchmods,
    font=("Arial", 12, "bold"),
    bg="#3498db",
    fg="white",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2"
                        )
#button to launc with mods
launchmod.pack(pady=20)
nolaunchmod = tk.Button(root, text="Launch without mods", command=launchnomod,
    font=("Arial", 12, "bold"),
    bg="#3498db",
    fg="white",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2"
                        )

nolaunchmod.pack(pady=20)
#checkbox for enable console
checkbox = tk.Checkbutton(root, text= 'Enable debug console', variable=checkdebug)
checkbox.pack()
#run screen
root.mainloop()




