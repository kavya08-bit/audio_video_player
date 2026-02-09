import tkinter as tk
#making window
root = tk.Tk()
root.title("Media PLayer")
root.geometry("800x500")
root.configure(bg="black")

label = tk.Label(root,text="No file loaded")
label.pack()

# frames
video_frame = tk.Frame(root, bg="black", height=400)
video_frame.pack(fill="x")

control_frame = tk.Frame(root)
control_frame.pack()

# function
def play():
    print("Play clicked")

def pause():
    print("Pause clicked")

def stop():
    print("Stop clicked")

# button
btn_play = tk.Button(control_frame, text="Play",command=play)
btn_play.pack(side="left")

btn_pause = tk.Button(control_frame, text="Pause",command=pause)
btn_pause.pack(side="left")

btn_stop = tk.Button(control_frame, text="Stop",command=stop)
btn_stop.pack(side="left")

#running loop
root.mainloop()