import tkinter as tk
import math

root=tk.Tk()
root.title("tree")
root.geometry("600x500")
root.config(bg="red3")

canvas=tk.Canvas(root, width=400 , height=700, bg="black")
canvas.pack(pady=20)

triangle= canvas.create_polygon(
    70,700,
    330,700,
    200,100,
    fill="yellow2")
triangle= canvas.create_polygon(
    85,700,
    300,700,
    200,100,
    fill="yellow")
triangle= canvas.create_polygon(
    100,600,
    300,600,
    200,500,
    fill="firebrick1")
triangle= canvas.create_polygon(
    110,550,
    290,550,
    200,450,
    fill="firebrick2")
triangle= canvas.create_polygon(
    120,500,
    280,500,
    200,400,
    fill="firebrick3")

oval= canvas.create_oval(
    140,675,
    250,700,
    fill="black")
rectangle= canvas.create_rectangle(
    175,600,
    215,700,
    fill="tomato4")

oval = canvas.create_oval(
    170,120,
    230,70,
    fill="seashell4")
oval = canvas.create_oval(
    173,120,
    227,73,
    fill="snow")

oval= canvas.create_oval(
    130,130,
    270,100,
    fill="gray62")
oval= canvas.create_oval(
    170,120,
    230,130,
    fill="lightblue")
oval= canvas.create_oval(
    300,30,
    360,90,
    fill="red")
oval= canvas.create_oval(
    310,20,
    370,80,
    fill="black")


   




root.mainloop()

