import turtle


def koch(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        koch(t, order - 1, size / 3)
        t.left(60)

        koch(t, order - 1, size / 3)
        t.right(120)

        koch(t, order - 1, size / 3)
        t.left(60)

        koch(t, order - 1, size / 3)


def snowflake(order):
    t = turtle.Turtle()
    t.speed(0)

    screen = turtle.Screen()
    screen.bgcolor("white")

    t.penup()
    t.goto(-100, 50)  # трохи по центру
    t.pendown()

    for _ in range(3):
        koch(t, order, 200)
        t.right(120)

    turtle.done()


def main():
    try:
        level = int(input("Введи рівень рекурсії (наприклад 2-4): "))
        snowflake(level)
    except Exception as e:
        print("Щось пішло не так:", e)