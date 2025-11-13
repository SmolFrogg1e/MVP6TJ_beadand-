import turtle
import datetime
import os
from CSFD_betuk import (
    csfd_draw_A,
    csfd_draw_B,
    csfd_draw_C,
    csfd_draw_D
)

LETTER_WIDTH = 60
START_X = -220
START_Y = 0
MAX_CHARS = 8

class CSFDWriter:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(800, 400)
        self.screen.title("A B C D szójáték")
        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.penup()
        self.letter_index = 0
        self.current_word = []
        self.draw_ui()
        self.screen.onclick(self.csfd_on_click)
        self.writer = turtle.Turtle()
        self.writer.hideturtle()
        self.writer.penup()
        self.update_status()

    def draw_button(self, x, y, w, h, label):
        b = turtle.Turtle()
        b.hideturtle()
        b.speed(0)
        b.penup()
        b.goto(x, y)
        b.pendown()
        b.goto(x + w, y)
        b.goto(x + w, y - h)
        b.goto(x, y - h)
        b.goto(x, y)
        b.penup()
        b.goto(x + w/2, y - h/2 - 10)
        b.write(label, align="center", font=("Arial", 16, "bold"))
        return (x, y - h, x + w, y)

    def draw_ui(self):
        bx = -260
        by = 140
        size_w = 80
        size_h = 40
        self.btnA = self.draw_button(bx, by, size_w, size_h, "A")
        self.btnB = self.draw_button(bx + 90, by, size_w, size_h, "B")
        self.btnC = self.draw_button(bx + 180, by, size_w, size_h, "C")
        self.btnD = self.draw_button(bx + 270, by, size_w, size_h, "D")
        self.btnSave = self.draw_button(200, by, 120, size_h, "MENTÉS")
        self.btnExit = self.draw_button(200, -120, 120, size_h, "KILÉPÉS")
        self.pen.penup()
        self.pen.goto(START_X, START_Y)
        self.pen.setheading(0)

    def csfd_on_click(self, x, y):
        if self.point_in_rect(x, y, self.btnA):
            self.csfd_press_letter("A")
        elif self.point_in_rect(x, y, self.btnB):
            self.csfd_press_letter("B")
        elif self.point_in_rect(x, y, self.btnC):
            self.csfd_press_letter("C")
        elif self.point_in_rect(x, y, self.btnD):
            self.csfd_press_letter("D")
        elif self.point_in_rect(x, y, self.btnSave):
            self.csfd_save_word()
        elif self.point_in_rect(x, y, self.btnExit):
            self.screen.bye()

    def point_in_rect(self, x, y, rect):
        left, bottom, right, top = rect
        return left <= x <= right and bottom <= y <= top

    def csfd_press_letter(self, ch):
        if len(self.current_word) >= MAX_CHARS:
            return
        x = START_X + self.letter_index * LETTER_WIDTH
        y = START_Y
        if ch == "A":
            csfd_draw_A(self.pen, x, y)
        elif ch == "B":
            csfd_draw_B(self.pen, x, y)
        elif ch == "C":
            csfd_draw_C(self.pen, x, y)
        elif ch == "D":
            csfd_draw_D(self.pen, x, y)
        self.letter_index += 1
        self.current_word.append(ch)
        self.update_status()

    def update_status(self):
        self.writer.clear()
        self.writer.goto(0, 150)
        self.writer.write("Jelenlegi szó: " + "".join(self.current_word),
                          align="center", font=("Arial", 18, "normal"))
        self.writer.goto(0, -150)
        self.writer.write(f"Karakterek: {len(self.current_word)}/{MAX_CHARS}",
                          align="center", font=("Arial", 12, "normal"))

    def csfd_save_word(self):
        word = "".join(self.current_word)
        if word == "":
            return
        filename = "csfd_eddigi_szavak.txt"
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        line = f"{timestamp} {word}\n"
        with open(filename, "a", encoding="utf-8") as f:
            f.write(line)
        self.writer.goto(0, -180)
        self.writer.write(f"Mentve: {filename}", align="center", font=("Arial", 10, "italic"))