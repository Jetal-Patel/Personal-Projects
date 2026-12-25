# This script creates a rock paper scissors game with five rounds.
from tkinter import *
from tkinter.font import Font
import random

round = 0 
row_number = 3
userscore = 0
cpuscore = 0
root = Tk()

# User Score Incrementation Function Definition
def UserScore():
    global userscore
    userscore += 1

# CPU Score Incrementation Function Definition
def CPUScore():
    global cpuscore
    cpuscore += 1

# Round Number Incremention and Stop After 5 Function Definition
def Round():
    global round 
    round += 1
    if (round == 5):
     Results()

# Row Number Incrementation Function Definition
def Row_Number():
    global row_number
    row_number += 1

# Winner Determination Function Definition
def Winner():
    if (userscore > cpuscore):
        return "USER"

    elif (cpuscore > userscore):
        return "CPU"

    else:
       return "It's a TIE"

# End Results Function Definition
def Results():
      userlabel = Label(root, text = "User Score: " + str(userscore))
      userlabel.grid(row = row_number + 1, column = 0)
      cpulabel = Label(root, text = "CPU Score: " + str(cpuscore))
      cpulabel.grid(row = row_number + 2, column = 0)
      winnerlabel = Label(root, text = "Winner: " + Winner())
      winnerlabel.grid(row = row_number + 3, column = 0)
     

# Rock Click Function Definiton
def Rock_Click():
         temp_choice = random.randint(1,3)
         if (temp_choice == 1):
           label1 = Label(root, text="You chose Rock. CPU chose Rock")
           label1.grid(row = row_number, column = 0)
           Row_Number()
           Round()
         

         elif (temp_choice == 2):
           label2 = Label(root, text="You chose Rock. CPU chose Paper")
           label2.grid(row = row_number, column = 0)
           CPUScore()
           Row_Number()
           Round()
           
         elif (temp_choice == 3):
           label3 = Label(root, text="You chose Rock. CPU chose Scissors")
           label3.grid(row = row_number, column = 0)
           UserScore()
           Row_Number()
           Round()
           
# Paper Click Function Definition
def Paper_Click():
         temp_choice = random.randint(1,3)
         if (temp_choice == 1):
           label1 = Label(root, text="You chose Paper. CPU chose Rock")
           label1.grid(row = row_number, column = 0)
           UserScore()
           Row_Number()
           Round()
           
         elif (temp_choice == 2):
           label2 = Label(root, text="You chose Paper. CPU chose Paper")
           label2.grid(row = row_number, column = 0)
           Row_Number()
           Round()

         elif (temp_choice == 3):
           label3 = Label(root, text="You chose Paper. CPU chose Scissors")
           label3.grid(row = row_number, column = 0)
           CPUScore()
           Row_Number()
           Round()
           
# Scissors Click Function Definition
def Scissors_Click(): 
         temp_choice = random.randint(1,3)
         if (temp_choice == 1):
           label1 = Label(root, text="You chose Scissors. CPU chose Rock")
           label1.grid(row = row_number, column = 0)
           CPUScore()
           Row_Number()
           Round()

         elif (temp_choice == 2):
           label2 = Label(root, text="You chose Scissors. CPU chose Paper")
           label2.grid(row = row_number, column = 0)
           UserScore()
           Row_Number()
           Round()
           
         elif (temp_choice == 3):
           label3 = Label(root, text="You chose Scissors. CPU chose Scissors")
           label3.grid(row = row_number, column = 0)
           Row_Number()
           Round()


root.title("Rock Paper Scissors") # Defines the Window Title
root.geometry("580x500") # Defines the Window Size
Title_font = Font(family="Impact", size=48, weight="normal") # Defines Title Font
Title = Label(root, text="ROCK PAPER SCISSORS", font=Title_font, fg="purple") # Defines the Title
Title.grid(row=0, column=0) # Places the Title at the top

User_font = Font(family="Impact", size=24, weight="normal") # Defines User Font
User = Label(root, text="USER 1", font=User_font, fg="green") # Defines the User Label
User.grid(row=1, column=0, sticky=W) # Places the User Label on the left hand side


CPU_font = Font(family="Impact", size=24, weight="normal") # Defines User Font
CPU = Label(root, text="CPU", font=CPU_font, fg="black") # Defines the User Label
CPU.grid(row=1, column=0, sticky=E) # Places the User Label on the left hand side

RockButton = Button(root, text="ROCK", bg="white", padx=29, pady=5, command = Rock_Click) # Defines the Rock Button
RockButton.grid(row = 3, column = 0, sticky=W) # Places the Rock Button on the left hand side
PaperButton = Button(root, text="PAPER", bg="white", padx=27, pady=5, command = Paper_Click) # Defines the Paper Button 
PaperButton.grid(row = 4, column = 0, sticky=W) # Places the Paper Button on the left hand side
ScissorsButton = Button(root, text="SCISSORS", bg="white", padx=20, pady=5, command = Scissors_Click) # Defines the Scissors Button
ScissorsButton.grid(row = 5, column = 0, sticky=W) # Places the Scissors Button on the left hand side



root.mainloop()