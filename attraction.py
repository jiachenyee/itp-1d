from region import Region

class Attraction(Region):
    def __init__(self, name, description, perimeter_coordinates, entry_point):
        super().__init__(perimeter_coordinates)
        if not(type(name) == str and type(description) == str and type(entry_point) == tuple and len(entry_point) == 2 and type(entry_point[0]) == int and type(entry_point[1]) == int):
            raise TypeError("`name` and `description` needs to be a string, `entry_point` is a tuple with (x, y)")
        
        self._name = name
        self._description = description
        self._entry_point = entry_point
        self._perimeter_coordinates = perimeter_coordinates

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def __str__(self):
        return f"(name: \"{self._name}\", description: \"{self._description}\")\n{self.region_string_representation(self._entry_point)}"
