class Region:
    def __init__(self, perimeter_coordinates):
        if not self._validate_perimeter_coordinates(perimeter_coordinates):
            raise TypeError("Invalid perimeter_coordinates")

        self._perimeter_coordinates = perimeter_coordinates

    def _validate_perimeter_coordinates(perimeter_coordinates):
        return type(perimeter_coordinates) == list and sum([1 if type(i) == tuple and len(i) == 2 and type(i[0]) == int and type(i[1]) == int else 0 for i in perimeter_coordinates]) == len(perimeter_coordinates)

    def get_perimeter_coordinates(self):
        return self.get_perimeter_coordinates