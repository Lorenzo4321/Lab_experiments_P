import tkinter as tk
import tkinter.font as tkFont
import os


name = []
number = []
EEGlab_var = []
class App:
    def __init__(self, LabRecorder_path, Keybord_path, proccess):
        #setting title
        root = tk.Tk()
        root.title("GUI_HBFS")
        self.root = root
        #setting window size
        width=270
        height=400
        win_sep = 60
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
        self.proccess = proccess

        GLabel_118=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_118["font"] = ft
        GLabel_118["fg"] = "#333333"
        GLabel_118["justify"] = "center"
        GLabel_118["text"] = "Name:"
        GLabel_118.place(x=30,y=win_sep,width=70,height=25)

        name = tk.StringVar()
        par_name=tk.Entry(root, textvariable=name)
        par_name["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        par_name["font"] = ft
        par_name["fg"] = "#333333"
        par_name["justify"] = "left"
        par_name["text"] = ""
        par_name.place(x=120, y=win_sep, width=70, height=25)
        self.name = par_name

        GLabel_370=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_370["font"] = ft
        GLabel_370["fg"] = "#333333"
        GLabel_370["justify"] = "center"
        GLabel_370["text"] = "Number:"
        GLabel_370.place(x=40,y=win_sep*2,width=70,height=25)

        num = tk.StringVar
        par_num=tk.Entry(root, textvariable=num)
        par_num["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_num["font"] = ft
        par_num["fg"] = "#333333"
        par_num["justify"] = "left"
        par_num["text"] = ""
        par_num.place(x=120, y=win_sep*2, width=70, height=25)
        self.num = par_num

        Ni_button=tk.Button(root)
        Ni_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=12)
        Ni_button["font"] = ft
        Ni_button["fg"] = "#000000"
        Ni_button["justify"] = "center"
        Ni_button["text"] = "Ni Card"
        Ni_button.place(x=100,y=win_sep*3,width=70,height=35)
        Ni_button["command"] = self.Ni_button

        Keyboard_Button = tk.Button(root)
        Keyboard_Button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=12)
        Keyboard_Button["font"] = ft
        Keyboard_Button["fg"] = "#000000"
        Keyboard_Button["justify"] = "center"
        Keyboard_Button["text"] = "Keyboard"
        Keyboard_Button.place(x=80,y=win_sep*4,width=120,height=35)
        Keyboard_Button["command"] = self.Keyboard_Button

        LabRecorder_button = tk.Button(root)
        LabRecorder_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=12)
        LabRecorder_button["font"] = ft
        LabRecorder_button["fg"] = "#000000"
        LabRecorder_button["justify"] = "center"
        LabRecorder_button["text"] = "Lab Recorder"
        LabRecorder_button.place(x=90,y=win_sep*5,width=95,height=35)
        LabRecorder_button["command"] = self.LabRecorder_button

        ok_button=tk.Button(root)
        ok_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        ok_button["font"] = ft
        ok_button["fg"] = "#000000"
        ok_button["justify"] = "center"
        ok_button["text"] = "Ok"
        ok_button.place(x=20,y=win_sep*6,width=70,height=25)
        ok_button["command"] = self.ok_command

        cancel_button=tk.Button(root)
        cancel_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        cancel_button["font"] = ft
        cancel_button["fg"] = "#000000"
        cancel_button["justify"] = "center"
        cancel_button["text"] = "Cancel"
        cancel_button.place(x=180,y=win_sep*6,width=70,height=25)
        cancel_button["command"] = self.cancel

    def LabRecorder_button(self):
        self.LabRecorder_var = 1
        os.startfile(self.LabRecorder_path)

    def Keyboard_Button(self):
        self.Keyboard_var = 1
        os.startfile(self.Keybord_path)

    def ok_command(self):
        self.num = self.num.get()
        self.name = self.name.get()
        global name
        global number
        global EEGlab_var
        name.append(self.name)
        number.append(self.num)
        EEGlab_var.append(self.EEGlab_var)
        self.root.destroy()

    def cancel(self):
        self.Quit_var = 1
        quit()

    def Ni_button(self):
        self.Ni_var = 1
        self.proccess.start()

    def num(self):
        return self.num()




        app.root.mainloop()

        if app.Quit_var == 0:

            if app.Ni_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='No Ni Card Signal. \nWould you like to proceed?', )
                if result is False:
                    quit()

            # message if LabRecorder not activated
            if app.LabRecorder_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='LabRecorder not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()
            else:
                s = socket.create_connection(("", 22345))

            # message if Keyboard is not activated
            if app.Keyboard_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='Keyboard.exe is not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()

        else:
            quit()
