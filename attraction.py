from region import Region

# Create object Attraction, taking a Region as parameter
class Attraction(Region):
    def __init__(self, 
                 name: str, 
                 emoji: str,
                 description: str,
                 region_polygon_vertices: list[tuple[int, int]],
                 entry_point: tuple[int, int],
                 coordinate_space_origin: tuple[int, int],
                 color: str):
        """
        Initialize the Attraction object.
        """
        super().__init__(region_polygon_vertices=region_polygon_vertices, coordinate_space_origin=coordinate_space_origin)
        if not(type(name) == str and type(description) == str and type(entry_point) == tuple and len(entry_point) == 2 and type(entry_point[0]) == int and type(entry_point[1]) == int):
            raise TypeError("`name` and `description` needs to be a string, `entry_point` is a tuple with (x, y)")
        
        self._name = name
        self._emoji = emoji
        self._description = description
        self._entry_point = entry_point
        self._color = color

    @staticmethod
    def from_json(json: dict):
        """
        Create an Attraction objcet from a JSON dictionary object.

        Args:
            json (dict): JSON data dictionary
        """
        
        name = json["name"]
        emoji = json["emoji"]
        description = json["description"]
        region_polygon_vertices = [(point["x"], point["y"]) for point in json["region_polygon_vertices"]]
        entry_point = (json["entry_point"]["x"], json["entry_point"]["y"])
        coordinate_space_origin = (json["coordinate_space_origin"]["x"], json["coordinate_space_origin"]["y"])
        color = json["color"]

        return Attraction(name, emoji, description, region_polygon_vertices, entry_point, coordinate_space_origin, color)

    # Getters for the name of the Attraction object
    def get_name(self):
        return self._name
    
    # Getters for the color of the Attraction object
    def get_color(self):
        return self._color
    
    # Getters for the emoji of the Attraction object
    def get_emoji(self):
        return self._emoji
    
    # Getters for the description of the Attraction object
    def get_description(self):
        return self._description
    
    # Getters for the entry point of the Attraction object
    def get_entry_point(self):
        return (self._entry_point[0] + self._coordinate_space_origin[0], self._entry_point[1] + self._coordinate_space_origin[1])

    def case_insensitive_contains(self, query: str):
        lowered_name = self._name.lower()
        lowered_description = self._description.lower()
        lowered_query = query.lower()

        return lowered_query in lowered_name or lowered_query in lowered_description

    # Getters for name and description of the Attraction object in certain format
    def __str__(self):
        return f"(name: \"{self._name}\", description: \"{self._description}\")\n{self.region_string_representation(self._entry_point)}"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Attraction):
            return NotImplemented

        return self._name == value._name

    def key(self):
        return self._name.replace(" ", "_").replace("'", "_").lower()