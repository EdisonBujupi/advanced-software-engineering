from rectangle import Rectangle


class Square(Rectangle):
    def __init__(self, color, side):
        super().__init__(color, side, side)
