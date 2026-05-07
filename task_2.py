import turtle


def koch_curve(t, length, level):
    """
    Малюємо одну лінію Коха.
    Якщо рівень 0 — просто малюємо лінію.
    Інакше ділимо лінію на 4 частини рекурсивно.
    """
    if level == 0:
        t.forward(length)
    else:
        length = length / 3
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)


def koch_snowflake(level):
    screen = turtle.Screen()
    screen.title("Koch Snowflake")

    t = turtle.Turtle()
    t.speed(0)

    # Початкова позиція, щоб сніжинка була по центру
    t.penup()
    t.goto(-200, 100)
    t.pendown()

    length = 400

    # Сніжинка складається з трьох кривих Коха
    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)

    screen.mainloop()


def main():
    try:
        level = int(input("Enter recursion level: "))
        if level < 0:
            print("Level must be 0 or more.")
            return
        koch_snowflake(level)
    except ValueError:
        print("Please enter a number.")


if __name__ == "__main__":
    main()
