from region import Region

class Landmark(Region):
    def __init__(self, name, perimeter_coordinates):
        super().__init__(perimeter_coordinates)
        if not(type(name) == str):
            raise TypeError("`name` needs to be a string.")
        
        self._name = name

        self._perimeter_coordinates = perimeter_coordinates

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def __str__(self):
        return f"(name: \"{self._name}\", description: \"{self._description}\")"
