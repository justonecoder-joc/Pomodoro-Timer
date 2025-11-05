#Import the required Libraries  
from tkinter import *
from tkinter import ttk
import time



#Create an instance of Tkinter frame
win= Tk()

#Set the geometry of Tkinter frame
win.geometry("400x100")
win.title("Pomodoro Timer")

work_time = 20 # Minutes
rest_time = 1 # Minutes
timer_val = work_time
ms_step = 10

mili_seconds = 0 
seconds = 0 
minutes = timer_val
m_change = False
s_change = False
state = "Work!"

def pomodoro_timer_upcount():
   global mili_seconds
   global seconds
   global minutes
   mili_seconds = mili_seconds + 1 if (mili_seconds <= 1000) else 0
   minutes = minutes + 1 if (seconds == 2) else minutes
   seconds = seconds + 1 if (mili_seconds == 1000) else seconds
   seconds = 0 if (seconds == 60) else seconds
   mili_seconds = 0 if (mili_seconds == 1000) else mili_seconds

   time_str = f"m:s:ms : {minutes}:{seconds}:{mili_seconds}"
   label.configure(text=time_str)
   win.after(1, pomodoro_timer)


def pomodoro_timer():
   global mili_seconds
   global seconds
   global minutes

   global m_change
   global s_change
   global state
   global timer_val

   
   if (mili_seconds == 0):
      s_change = True

   if (seconds == 0 and s_change):
      m_change = True

   if (s_change):
      seconds = seconds - 1 if (seconds > 0) else 59
      s_change = False

   if (m_change):
      minutes = minutes - 1 if (minutes > 0) else minutes
      m_change = False

   mili_seconds = mili_seconds - ms_step if (mili_seconds > 0) else (1000 - ms_step)

   if (minutes == 0 and seconds == 0 and mili_seconds == 0): # Condition to change status.
      timer_val = rest_time if (timer_val == work_time) else work_time
      minutes = timer_val
      state = "Rest!" if (state == "Work!") else "Work!"
      win.attributes('-topmost', True)
      win.attributes('-topmost', False)
   

   time_str = f"m:s:ms : {'0'*(2-len(str(minutes)))}{minutes}:{'0'*(2-len(str(seconds)))}{seconds}:{'0'*(3-len(str(mili_seconds)))}{mili_seconds}"
   label.configure(text=time_str)
   state_label.configure(text=state)
   win.after(ms_step, pomodoro_timer)





def display_text():
   time_named_tuple = time.localtime()
   formatted_time = time.strftime("%M:%S", time_named_tuple)

   # global entry
   # string= entry.get()
   label.configure(text=formatted_time)

#Initialize a Label to display the User Input
label=Label(win, text="", font=("Courier 22 bold"))
label.pack()

state_label=Label(win, text=state, font=("Courier 22 bold"))
state_label.pack(pady=20)

def update_time():
  current_time = time.strftime("%H:%M:%S") # Format the time
  label.config(text=current_time)
  win.after(1000, update_time) # Call update_time again after 1 second (1000ms)

#Create a Button to validate Entry Widget
# ttk.Button(win, text= "Okay",width= 20, command= display_text).pack(pady=20)

# update_time()
pomodoro_timer()
win.mainloop()