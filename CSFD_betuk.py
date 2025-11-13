import turtle

LETTER_WIDTH = 60
LETTER_HEIGHT = 100

def csfd_move_pen(pen, x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

def csfd_draw_A(pen, x, y):
    height = LETTER_HEIGHT
    width = LETTER_WIDTH - 20
    crossbar_height = height / 2.3
    csfd_move_pen(pen, x, y - 10)
    pen.setheading(70)
    pen.pendown()
    pen.forward(height)
    pen.setheading(-70)
    pen.forward(height)
    csfd_move_pen(pen, x + 10, y - 10 + crossbar_height)
    pen.setheading(0)
    pen.pendown()
    pen.forward(width - 20)
    pen.penup()

def csfd_draw_B(pen, x, y):
    csfd_move_pen(pen, x + 8, y - 10)
    pen.setheading(90)
    pen.forward(LETTER_HEIGHT - 10)
    pen.right(90)
    pen.circle(-18, 180)
    pen.left(180)
    pen.circle(-18, 180)
    pen.penup()

def csfd_draw_C(pen, x, y):
    radius = LETTER_HEIGHT / 2.2
    top_offset = LETTER_HEIGHT / 2
    csfd_move_pen(pen, x + radius + 10, y - 10 + top_offset)
    pen.setheading(180)
    pen.pendown()
    pen.circle(radius, 200)
    pen.penup()

def csfd_draw_D(pen, x, y):
    csfd_move_pen(pen, x + 8, y - 10)
    pen.setheading(90)
    pen.forward(LETTER_HEIGHT - 10)
    pen.right(90)
    pen.circle(-40, 180)
    pen.penup()