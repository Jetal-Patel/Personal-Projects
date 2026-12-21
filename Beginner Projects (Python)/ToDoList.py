'''This program is a basic task list that allows the user to type in tasks, add them to the list, and then delete selected tasks or clear the whole list'''

from tkinter import *
from tkinter.font import Font

root = Tk()
root.title('Task List') # Title of the bar

Title_font = Font(family="Impact", size=48, weight="normal") # Defines Title Font
Title= Label(root, text="TO DO LIST", font=Title_font, fg="orange") # Defines the Title
Title.grid(row=0, column=1) # Places the Title at the top

spacer = Label(root, text="") # Defines the spacer
spacer.grid(row=1, column=1, padx=10, pady=3)  # Places the spacer under the Title
entry = Entry(root, width=80) # Defining User Entry Box
entry.grid(row=2,column=1) # Placing User Entry Box at the top

spacer1 = Label(root, text="") # Defines the second spacer
spacer1.grid(row=4, column=1, padx=10, pady=3)  # Placing the second spacer under the AddTask Button

listbox = Listbox(root, selectmode=MULTIPLE, height=10, width = 80) # Defining the Listbox
listbox.grid(row = 5, column = 1) # Placing the Listbox


# myAdd function adds the user entry to the end of the Listbox
def myAdd(): 
    listbox.insert(END, entry.get())
    
# myDelete function deletes the selected tasks
def myDelete():
    selected = listbox.curselection()
    for index in reversed(selected):
        listbox.delete(index)

# myClear function clears the Listbox 
def myClear():
    listbox.delete(0, END)

AddTask_Button = Button(root, text="ADD TASK", fg="white", bg="light green", padx=25, pady=2, command=myAdd) # Defines the AddTask Button
AddTask_Button.grid(row = 3, column = 1) # Places the AddTask Button under the user input section

DeleteTask_Button = Button(root, text="DELETE TASK", fg="white", bg="red", padx=78, pady=2, command=myDelete) # Defines the DeleteTask Button
DeleteTask_Button.grid(row = 6, column = 1, sticky=W) # Places the DeleteTask Button under the ListBox

ClearAllTasks_Button = Button(root, text="CLEAR ALL TASKS", fg="white", bg="purple", padx=78, pady=2, command=myClear) # Defines the ClearAllTasks Button
ClearAllTasks_Button.grid(row = 6, column = 1, sticky=E) # Places the ClearAllTasks Button under the ListBox





root.mainloop()


