import time
import tkinter as tk
from tkinter import messagebox
import random

cups = {
    "black":"cups\\black.png",
    "brown":"cups\\brown.png",
    "darkRed":"cups\\darkRed.png",
    "gold":"cups\\gold.png",
    "gray":"cups\\gray.png",
    "green":"cups\\green.png",
    "lime":"cups\\lime.png",
    "orange":"cups\\orange.png",
    "purple":"cups\\purple.png",
    "red":"cups\\red.png",
    "rose":"cups\\rose.png",
    "turquoise":"cups\\turquoise.png",
    "yellow":"cups\\yellow.png",
}

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sort The Cups")
        
        self.level = 1
        self.number_of_cups_appears = 3
        
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0,weight=1)
        container.grid_columnconfigure(0,weight=1)

        frame = mainPage(parent=container, controller=self)
        frame.pack()
        
    def level_up(self):
        self.level +=1
        if self.level % 5 == 0:
            self.number_of_cups_appears += 1
            
        if self.number_of_cups_appears > 13:
            self.number_of_cups_appears = 13


class mainPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__()
        self.controller = controller
        self.cups_to_appeare = []
        number_of_cups_appears = controller.number_of_cups_appears
        self.cups_to_chick = []
        self.color_names = list(cups.keys())
        self.images = []
        self.buttons = []
        self.first_clicked = None
        self.HowManyTrue = 0
        self.start_time = time.time()
        self.refresh(number_of_cups_appears)
        self.time_label = tk.Label(self,text="0",font=("Helvetica", 12, "bold"), fg="green")
        self.time_label.grid(row=0,column=2)
        
        self.check_order()
        self.update_time()
        
        
    def refresh(self, numberOfCups):
        self.cups_to_chick = random.sample(self.color_names, numberOfCups)
        self.cups_to_appeare = random.sample(self.cups_to_chick, numberOfCups)
        self.images = []
        self.buttons = []
        for color in self.cups_to_appeare:
            color_photo = tk.PhotoImage(file=f"{cups[color]}")
            self.images.append(color_photo)
        self.create_widgets(numberOfCups)

    def create_widgets(self, numberOfCups):
        self.HowManyTrueLabel = self.level_label = tk.Label(self,text=f"HowManyTrue: {self.HowManyTrue}",font=("", 12, "bold"), fg="green")
        self.HowManyTrueLabel.grid(row=0,column=0)
        
        self.level_label = tk.Label(self,text=f"level: {self.controller.level}",font=("", 12, "bold"), fg="green")
        self.level_label.grid(row=0,column=1)
        
        
        
        for i in range(numberOfCups):    
            cup = tk.Button(self,image=self.images[i], command=lambda i=i: self.on_button_click(i)) 
            cup.grid(row=1, column=i) 
            self.buttons.append(cup)   
    
    def on_button_click(self, index):
        if self.first_clicked is None:
            self.first_clicked = index
            self.buttons[index].config(relief=tk.SUNKEN)
        else:
            self.images[self.first_clicked], self.images[index] = self.images[index], self.images[self.first_clicked]

            self.cups_to_appeare[self.first_clicked], self.cups_to_appeare[index] = self.cups_to_appeare[index], self.cups_to_appeare[self.first_clicked]
            self.buttons[self.first_clicked].config(image=self.images[self.first_clicked], relief=tk.RAISED)
            self.buttons[index].config(image=self.images[index])
            self.first_clicked = None
            self.check_order()
    
    def check_order(self):
        if self.cups_to_chick == self.cups_to_appeare:
            tk.messagebox.showinfo("congratilation", "Now for the next Level wow")
            self.controller.level_up()
            self.refresh(self.controller.number_of_cups_appears)
        else:
            self.HowManyTrue = 0
            for i,j in zip(self.cups_to_appeare, self.cups_to_chick):
                if i == j:
                    self.HowManyTrue +=1
            self.HowManyTrueLabel.config(text=f"HowManyTrue: {self.HowManyTrue}")
    
    
    def update_time(self):
        elepsed_time = time.time() - self.start_time
        if elepsed_time > 300:
            self.time_label.config(fg="red")
        if elepsed_time > 600 and elepsed_time <601:
            response = messagebox.askyesno("long time", "you have been playing for 10 minutes stright your ayes are going to hurt do you wanna continue")
            if not response:
                self.controller.quit()
        self.time_label.config(text= int(elepsed_time))
        self.after(1000, self.update_time)
        







if __name__ == '__main__':
    app = App()
    app.mainloop()
