from region import Region

# Create object Landmark, taking a Region as parameter
class Landmark(Region):

    # Initialize the Landmark object with a name and perimeter coordinates
    def __init__(self, name, perimeter_coordinates, coordinate_space_origin=(0, 0)):
        super().__init__(perimeter_coordinates, coordinate_space_origin)

        # Validate the input type for name
        if not(type(name) == str):
            raise TypeError("`name` needs to be a string.")
        
        self._name = name

        self._perimeter_coordinates = perimeter_coordinates

    # Getters for the name of the Landmark object
    def get_name(self):
        return self._name

    # Getters for name of the Landmark object in certain format
    def __str__(self):
        return f"(name: \"{self._name}\")\n{self.region_string_representation()}"
