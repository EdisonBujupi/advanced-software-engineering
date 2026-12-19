from rectangle import Rectangle
from circle import Circle
from square import Square


def main():
    shapes = [
        Rectangle("red", 4, 5),
        Circle("blue", 3),
        Square("green", 4),
    ]
    for shape in shapes:
        print(type(shape).__name__, shape.color,
              "sipërfaqja", round(shape.calculate_area(), 2),
              "perimetri", round(shape.calculate_perimeter(), 2))


if __name__ == "__main__":
    main()
