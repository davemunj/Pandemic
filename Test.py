import tkinter as tk

window = tk.Tk()
map_frame = tk.Frame(master=window)
map_frame_label = tk.Label(master=map_frame, text="Map")
map_frame_label.pack()
button_1 = tk.Button(master=map_frame, text='Miami', width=15, height=1, bg="grey")
button_2 = tk.Button(master=map_frame, text='Istanbul', width=15, height=1, bg="grey")
button_3 = tk.Button(master=map_frame, text='Paris', width=15, height=1, bg="grey")
button_4 = tk.Button(master=map_frame, text='Shanghai', width=15, height=1, bg="grey")

button_1.pack()
button_2.pack()
button_3.pack()
button_4.pack()
map_frame.grid(row=2, column=1)
# map_frame.pack()

player_frame = tk.Frame(master=window)
player_frame_label = tk.Label(master=player_frame, text="Action selection")
player_frame_label.pack()
player_frame.grid(row=4, column=3)
# player_frame.pack()

window.mainloop()
