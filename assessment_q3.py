import turtle
import math


def draw_inward_edge(length, depth):
    """
    Draws one edge using the inward indentation rule recursively.
    Depth 0: straight line
    Depth n: 4 segments with turns making an inward equilateral "dent"
    """
    if depth == 0:
        turtle.forward(length)
        return

    third = length / 3

    # 1) first third
    draw_inward_edge(third, depth - 1)

    # 2) go inward
    turtle.right(60)
    draw_inward_edge(third, depth - 1)

    # 3) come back across (big turn)
    turtle.left(120)
    draw_inward_edge(third, depth - 1)

    # 4) return to original direction
    turtle.right(60)
    draw_inward_edge(third, depth - 1)


def draw_pattern_polygon(sides, side_length, depth):
    """
    Draw a regular polygon, but each side is drawn using the recursive inward edge.
    We draw the polygon clockwise so the indentation points inward (toward the center).
    """
    turn_angle = 360 / sides

    # Draw clockwise so "inward" is consistently on the right side of each edge
    for _ in range(sides):
        draw_inward_edge(side_length, depth)
        turtle.right(turn_angle)


def move_to_start(sides, side_length):
    """
    Move turtle to a reasonable starting position so the shape is visible.
    This isn't perfect for all inputs, but works well for typical assignment values.
    """
    # Rough radius of regular polygon from center to a vertex
    # R = s / (2*sin(pi/n))
    R = side_length / (2 * math.sin(math.pi / sides))

    turtle.penup()
    turtle.goto(-R, R)   # top-left-ish
    turtle.setheading(0)
    turtle.pendown()


def main():
    # --- User inputs ---
    sides = int(input("Enter the number of sides: "))
    side_length = float(input("Enter the side length: "))
    depth = int(input("Enter the recursion depth: "))

    # --- Simple input checks ---
    if sides < 3:
        print("Number of sides must be 3 or more.")
        return
    if side_length <= 0:
        print("Side length must be > 0.")
        return
    if depth < 0:
        print("Recursion depth must be 0 or more.")
        return

    # --- Turtle setup ---
    turtle.title("Recursive Inward Polygon Pattern")
    turtle.speed(0)
    turtle.hideturtle()
    turtle.tracer(False)  # makes drawing much faster

    move_to_start(sides, side_length)
    draw_pattern_polygon(sides, side_length, depth)

    turtle.tracer(True)
    turtle.done()


if __name__ == "__main__":
    main()
