import tkinter as tk
import tkinter.font as tkFont
import os

lang = []
name = []
number = []
EEGlab_var = []

class App:
    def __init__(self, LabRecorder_path, Keybord_path):
        # setting title
        root = tk.Tk()
        root.title("GUI_HBFS")
        self.root = root
        # setting window size
        width = 270
        height = 270
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)
        # self.lang_inst_var = 0
        self.EEGlab_var = 0
        # self.Keyboard_var = 0
        self.LabRecorder_var = 0
        # self.Ni_var = 0
        self.Quit_var = 0
        self.LabRecorder_path = LabRecorder_path
        self.Keybord_path = Keybord_path

        GLabel_118 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_118["font"] = ft
        GLabel_118["fg"] = "#333333"
        GLabel_118["justify"] = "center"
        GLabel_118["text"] = "Name:"
        GLabel_118.place(x=30, y=40, width=70, height=25)

        GLabel_370 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_370["font"] = ft
        GLabel_370["fg"] = "#333333"
        GLabel_370["justify"] = "center"
        GLabel_370["text"] = "Number:"
        GLabel_370.place(x=40, y=80, width=70, height=25)

        GLabel_400 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_400["font"] = ft
        GLabel_400["fg"] = "#333333"
        GLabel_400["justify"] = "center"
        GLabel_400["text"] = "Language:"
        GLabel_400.place(x=40, y=120, width=70, height=25)

        name = tk.StringVar()
        par_name = tk.Entry(root, textvariable=name)
        par_name["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_name["font"] = ft
        par_name["fg"] = "#333333"
        par_name["justify"] = "left"
        par_name["text"] = ""
        par_name.place(x=120, y=40, width=70, height=25)
        self.name = par_name

        num = tk.StringVar()
        par_num = tk.Entry(root, textvariable=num)
        par_num["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_num["font"] = ft
        par_num["fg"] = "#333333"
        par_num["justify"] = "left"
        par_num["text"] = ""
        par_num.place(x=120, y=80, width=70, height=25)
        self.num = par_num

        lang = tk.StringVar()
        par_lang = tk.Entry(root, textvariable=lang)
        par_lang["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_lang["font"] = ft
        par_lang["fg"] = "#333333"
        par_lang["justify"] = "left"
        par_lang["text"] = ""
        par_lang.place(x=120, y=120, width=70, height=25)
        self.lang = par_lang

        ok_button = tk.Button(root)
        ok_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        ok_button["font"] = ft
        ok_button["fg"] = "#000000"
        ok_button["justify"] = "center"
        ok_button["text"] = "Ok"
        ok_button.place(x=20, y=200, width=70, height=25)
        ok_button["command"] = self.ok_command

        cancel_button = tk.Button(root)
        cancel_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        cancel_button["font"] = ft
        cancel_button["fg"] = "#000000"
        cancel_button["justify"] = "center"
        cancel_button["text"] = "Cancel"
        cancel_button.place(x=180, y=200, width=70, height=25)
        cancel_button["command"] = self.cancel

    def ok_command(self):
        self.num = self.num.get()
        self.name = self.name.get()
        self.lang = self.lang.get()
        global name
        global number
        global lang
        global EEGlab_var
        name.append(self.name)
        number.append(self.num)
        lang.append(self.lang)
        EEGlab_var.append(self.EEGlab_var)
        self.root.destroy()

    def cancel(self):
        self.Quit_var = 1
        quit()

    def num(self):
        # return self.num()

        app.root.mainloop()

        if app.Quit_var == 0:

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

        else:
            quit()
