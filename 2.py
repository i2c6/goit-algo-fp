import turtle
import math

def draw_tree(t, branch_len, level):
    if level == 0:
        return

    t.forward(branch_len)
    t.left(45)
    draw_tree(t, branch_len * math.sqrt(2) / 2, level - 1)

    t.right(90)
    draw_tree(t, branch_len * math.sqrt(2) / 2, level - 1)

    t.left(45)
    t.backward(branch_len)

def main():
    try:
        level = int(input("Enter recursion level: "))
    except ValueError:
        print("Invalid input. Using default level 5.")
        level = 5

    screen = turtle.Screen()
    screen.title("Tree")

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)  # upwards
    t.penup()
    t.goto(0, -250)
    t.pendown()

    draw_tree(t, 120, level)
    screen.mainloop()

if __name__ == "__main__":
    main()
