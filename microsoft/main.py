import turtle

# Configuración de pantalla
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)
t.penup()

size = 100  # tamaño de cada cuadrado
gap = 20    # espacio entre cuadrados

def draw_square(color):
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.penup()

# Posición inicial (cuadrado superior izquierdo)
t.goto(-size - gap/2, size + gap/2)

# 🟥 Cuadrado rojo (arriba izquierda)
draw_square("#F25022")

# 🟩 Cuadrado verde (arriba derecha)
t.goto(gap/2, size + gap/2)
draw_square("#7FBA00")

# 🟦 Cuadrado azul (abajo izquierda)
t.goto(-size - gap/2, -gap/2)
draw_square("#00A4EF")

# 🟨 Cuadrado amarillo (abajo derecha)
t.goto(gap/2, -gap/2)
draw_square("#FFB900")

turtle.done()
