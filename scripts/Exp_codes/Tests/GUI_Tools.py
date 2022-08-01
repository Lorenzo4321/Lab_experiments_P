import tkinter as tk
import tkinter.font as tkFont
import os


EEGlab_var = []
class Gui_Tools:
    def __init__(self, LabRecorder_path, Keybord_path, EEG_path, impedence_path, proccess):
        #setting title
        root = tk.Tk()
        root.title("GUI_Tool")
        self.root = root
        #setting window size
        width=270
        height=450
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)
        self.EEGlab_var = 0
        self.Keyboard_var = 0
        self.LabRecorder_var = 0
        self.Ni_var = 0
        self.impedence_var = 0
        self.Quit_var = 0
        self.LabRecorder_path = LabRecorder_path
        self.Keybord_path = Keybord_path
        self.EEG_path = EEG_path
        self.impedence_path = impedence_path
        self.proccess = proccess

        Ni_button=tk.Button(root)
        Ni_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=12)
        Ni_button["font"] = ft
        Ni_button["fg"] = "#000000"
        Ni_button["justify"] = "center"
        Ni_button["text"] = "Ni Card"
        Ni_button.place(x=100,y=140,width=70,height=35)
        Ni_button["command"] = self.Ni_button

        startEEG_button=tk.Button(root)
        startEEG_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=12)
        startEEG_button["font"] = ft
        startEEG_button["fg"] = "#000000"
        startEEG_button["justify"] = "center"
        startEEG_button["text"] = "EEG channel"
        startEEG_button.place(x=80, y=190, width=120, height=35)
        startEEG_button["command"] = self.startEEG

        Keyboard_Button = tk.Button(root)
        Keyboard_Button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=12)
        Keyboard_Button["font"] = ft
        Keyboard_Button["fg"] = "#000000"
        Keyboard_Button["justify"] = "center"
        Keyboard_Button["text"] = "Keyboard"
        Keyboard_Button.place(x=80,y=250,width=120,height=35)
        Keyboard_Button["command"] = self.Keyboard_Button

        impedence_Button = tk.Button(root)
        impedence_Button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=12)
        impedence_Button["font"] = ft
        impedence_Button["fg"] = "#000000"
        impedence_Button["justify"] = "center"
        impedence_Button["text"] = "Impedence check"
        impedence_Button.place(x=80,y=300,width=120,height=35)
        impedence_Button["command"] = self.impedence_button_command

        LabRecorder_button = tk.Button(root)
        LabRecorder_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=12)
        LabRecorder_button["font"] = ft
        LabRecorder_button["fg"] = "#000000"
        LabRecorder_button["justify"] = "center"
        LabRecorder_button["text"] = "Lab Recorder"
        LabRecorder_button.place(x=90,y=350,width=95,height=35)
        LabRecorder_button["command"] = self.LabRecorder_button

        ok_button=tk.Button(root)
        ok_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        ok_button["font"] = ft
        ok_button["fg"] = "#000000"
        ok_button["justify"] = "center"
        ok_button["text"] = "Ok"
        ok_button.place(x=20,y=410,width=70,height=25)
        ok_button["command"] = self.ok_command

        cancel_button=tk.Button(root)
        cancel_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        cancel_button["font"] = ft
        cancel_button["fg"] = "#000000"
        cancel_button["justify"] = "center"
        cancel_button["text"] = "Cancel"
        cancel_button.place(x=180,y=410,width=70,height=25)
        cancel_button["command"] = self.cancel


    def LabRecorder_button(self):
        self.LabRecorder_var = 1
        os.startfile(self.LabRecorder_path)

    def Keyboard_Button(self):
        self.Keyboard_var = 1
        os.startfile(self.Keybord_path)

    def cancel(self):
        self.Quit_var = 1
        quit()

    def startEEG(self):
        self.EEGlab_var = 1
        os.startfile(self.EEG_path)

    def impedence_button_command(self):
        self.impedence_var = 1
        os.startfile(self.impedence_path)

    def Ni_button(self):
        self.Ni_var = 1
        self.proccess.start()

    def ok_command(self):
        self.root.destroy()

