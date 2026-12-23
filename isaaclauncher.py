import tkinter as tk
import os
import subprocess
from tkinter import filedialog
import customtkinter as ctk

#usual path for option ini file

donotdeletepath = os.path.join(os.path.expanduser('~'), 'Documents', 'optionini.text')
try:
    isaacpath = open(donotdeletepath, 'r').read()
except FileNotFoundError:
    isaacpath = os.path.join(os.path.expanduser('~'), 'Documents', 'My Games', "Binding of Isaac Repentance+",
                             'options.ini')

#screen setup
root = ctk.CTk()
root.geometry("300x300")
root.title('Isaac Launcher')

#variabel for textbox
checkdebug  = tk.BooleanVar()


ctk.set_appearance_mode("Dark")
root.tk.call('tk', 'scaling', 2)

#select path
def selectpath():
    global isaacpath
    isaacpath = filedialog.askopenfilename(title="Select a File")
    try:
        with open(donotdeletepath, 'x') as f:
            f.write(isaacpath)
    except FileExistsError:
        with open(donotdeletepath, 'w') as f:
            f.write(isaacpath)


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

#launch mods def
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
#launch without mods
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
getdir = ctk.CTkButton(root, text='select where the options.ini file is', command=selectpath, corner_radius=10, fg_color='green', border_width=1, border_color="black")


getdir.pack(pady=20)
getdir.pack()


#set to system dark
ctk.set_appearance_mode("Dark")

#launch mod button
launchmod = ctk.CTkButton(root, text="Launch with Mods", command=launchmods,
    font=("Arial", 20, "bold"),
    corner_radius=10,
    fg_color=("beige"),
    border_width= 1,
    border_color="black",
    text_color="black",
                        )
#button to launc with mods
launchmod.pack(pady=20)
nolaunchmod = ctk.CTkButton(root, text="Launch without mods", command=launchnomod,
    font=("Arial", 20, "bold"),
    corner_radius=10,
    fg_color=("beige"),
    border_width= 1,
    border_color="black",
    text_color="black",
                        )

nolaunchmod.pack(pady=20)
#checkbox for enable console
checkbox = ctk.CTkCheckBox(root, text= 'Enable debug console', variable=checkdebug)
checkbox.pack()
#run screen
root.mainloop()




