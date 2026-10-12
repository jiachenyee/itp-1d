from region import Region

class Attraction(Region):
    def __init__(self, name, description, perimeter_coordinates):
        super().__init__(perimeter_coordinates)
        if not(type(name) == str and type(description) == str):
            raise TypeError("`name` and `description` needs to be a string, perimeter_coordinates needs to be a list of tuples with an x and y value which are int.")
        
        self._name = name
        self._description = description

        self._perimeter_coordinates = perimeter_coordinates

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def __str__(self):
        return f"(name: \"{self._name}\", description: \"{self._description}\")"
