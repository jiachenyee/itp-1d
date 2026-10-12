from region import Region

# Create object Attraction, taking a Region as parameter
class Attraction(Region):
<<<<<<< HEAD

    # Initialize the Attraction object with a name, description, and perimeter coordinates
    def __init__(self, name, description, perimeter_coordinates):
        super().__init__(perimeter_coordinates)

        # Validate the input types for name and description
        if not(type(name) == str and type(description) == str):
            raise TypeError("`name` and `description` needs to be a string, perimeter_coordinates needs to be a list of tuples with an x and y value which are int.")
=======
    def __init__(self, name, description, perimeter_coordinates, entry_point):
        super().__init__(perimeter_coordinates)
        if not(type(name) == str and type(description) == str and type(entry_point) == tuple and len(entry_point) == 2 and type(entry_point[0]) == int and type(entry_point[1]) == int):
            raise TypeError("`name` and `description` needs to be a string, `entry_point` is a tuple with (x, y)")
>>>>>>> 095be91d47e4993208a13d0952bd45298b40b986
        
        self._name = name
        self._description = description
        self._entry_point = entry_point
        self._perimeter_coordinates = perimeter_coordinates

    # Getters for the name of the Attraction object
    def get_name(self):
        return self._name

    # Getters for the description of the Attraction object
    def get_description(self):
        return self._description

    # Getters for name and description of the Attraction object in certain format
    def __str__(self):
        return f"(name: \"{self._name}\", description: \"{self._description}\")\n{self.region_string_representation(self._entry_point)}"
