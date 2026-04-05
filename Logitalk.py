from customtkinter import *
from socket import *
import threading 
class Window(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("600x600")
        self.title("Logitalk")
        self.menu = CTkFrame(self)
        self.menu.place(x = 0,y = 0)
        #self.menu.configure(width = 0)
        self.menu.pack_propagate(False)
        self.s_menu = False
        self.w_menu = 0 
        self.t_menu = CTkLabel(self.menu, text = "Ваше ім'я")
        self.t_menu.pack(pady = 30)
        self.n_menu = CTkEntry(self.menu)
        self.n_menu.pack()
        self.button = CTkButton(self.menu , text = "Підключитися" , command = self.conect_to_server)
        self.button.pack(pady = 20)
        self.settings_menu = CTkButton(self, width = 30 , height = 30 , text = "@" , command = self.s_h)
        self.settings_menu.place(x = 5, y = 5)
        self.chat = CTkTextbox(self, state = "disable")
        self.chat.place(x = 0 , y = 150)
        self.message = CTkEntry(self, placeholder_text = " тут пишіть")
        self.message.place(x = 0 , y = 500)
        self.message.bind("<Return>", self.send_ent)
        self.sends = CTkButton(self, text = ">" , width = 20 , height = 20, command = self.send_msg)
        self.sends.place(x = 135 , y = 500)
        self.adaptive()

    def send_ent(self, event):
        self.send_msg()

    def conect_to_server(self):
        self.name = self.n_menu.get()
        try:
            self.c_socket = socket(AF_INET , SOCK_STREAM)
            self.c_socket.connect(("2.tcp.eu.ngrok.io", 14002))
            self.c_socket.send((self.name + "\n").encode())
            threading.Thread(target = self.r_message).start()
        except Exception as e:
            self.add_msg(f"Eror inf: {e}")

    def add_msg(self, text):
        self.chat.configure(state = "normal")
        self.chat.insert("end" , text + "\n")
        self.chat.configure(state = "disable")
        self.chat.see("end")

    def send_msg(self):
        msg = self.message.get()
        if msg:
            self.add_msg(f"{self.name}: {msg}")
            a = f"Text@{self.name}@{msg}\n" 
            try:
                self.c_socket.send(a.encode("utf-8"))
            except:
                pass
        self.message.delete(0, "end")

    def r_message(self):
        base = ""
        while True:
            try:
                data = self.c_socket.recv(4096).decode()
                if not data:
                    break
                base += data
                while "\n" in base:
                    line, base = base.split("\n", 1)
                    self.ununity(line)
            except:
                break
        self.c_socket.close()

    def ununity(self, line ):
        if not line:
            return
        parts = line.split("@")
        msg_type = parts[0]
        if msg_type == "Text":
            if len(parts) >= 3:
                name_p = parts[1]
                text = parts[2]
                self.add_msg(f"{name_p} : {text}")

    def adaptive(self):
        self.menu.configure(height = self.winfo_height())
        self.chat.configure(width = self.winfo_width() - self.menu.winfo_width(), height = self.winfo_height() - self.message.winfo_height() - 50)
        self.chat.place(x = self.menu.winfo_width(), y = 25)
        self.message.configure(width = self.winfo_width() - self.menu.winfo_width() - 40 , height = 30)
        self.message.place(x = self.menu.winfo_width(), y = self.winfo_height() - 40 )
        self.sends.configure(width = self.message.winfo_height() - 3, height = self.message.winfo_height() - 5) 
        self.sends.place(x = self.winfo_width() - 30 , y = self.winfo_height() - 35)
        self.after(20,self.adaptive)

    def s_h(self):
        if self.s_menu == True:
            self.s_menu = False
            self.close_menu()
        else:
            self.s_menu = True
            self.open_menu()
    def close_menu(self):
        if self.w_menu > 0:
            self.w_menu -= 20
            self.menu.configure(width = self.w_menu)
            self.after(20, self.close_menu)
    def open_menu(self):
        if self.w_menu < 200:
            self.w_menu += 20
            self.menu.configure(width = self.w_menu)
            self.after(20, self.open_menu)

win = Window()
win.mainloop()



