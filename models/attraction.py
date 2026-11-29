# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from models.region import Region
import json
import streamlit as st
from models.attractionqueue import AttractionQueue

# Create object Attraction, taking a Region as parameter
class Attraction(Region):
    def __init__(self, 
                name: str, 
                emoji: str,
                description: str,
                region_polygon_vertices: list[tuple[int, int]],
                entry_point: tuple[int, int],
                coordinate_space_origin: tuple[int, int],
                color: str,
                rating: list[float]):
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
        self._border_color = self.darken_hex(color)
        self._rating = rating
        self._queue = AttractionQueue(per_person_wait_time_s=20.0)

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
        rating = json["rating"] if "rating" in json else []

        return Attraction(name, emoji, description, region_polygon_vertices, entry_point, coordinate_space_origin, color, rating)

    # Getters for the name of the Attraction object
    def get_name(self) -> str:
        return self._name
    
    # Getters for the color of the Attraction object
    def get_color(self) -> str:
        return self._color

    # Getters for the border color of the Attraction object
    def get_border_color(self):
        return self._border_color
    
    # Getters for the emoji of the Attraction object
    def get_emoji(self) -> str:
        return self._emoji
    
    # Getters for the description of the Attraction object
    def get_description(self) -> str:
        return self._description
    
    # Getters for the entry point of the Attraction object
    def get_entry_point(self):
        return (self._entry_point[0] + self._coordinate_space_origin[0], self._entry_point[1] + self._coordinate_space_origin[1])

    def get_queue(self) -> AttractionQueue: 
        return self._queue

    def get_raw_entry_point(self):
        return self._entry_point

    def get_rating(self):
        """
        Get the rating of the Attraction object.

        Returns:
            float: The rating of the attraction.
        """
        return sum(self._rating)/len(self._rating)

    def add_rating(self, new_rating: float):
        """
        Add a new rating to the Attraction object.

        Args:
            new_rating (float): The new rating to add.
        """
        if not isinstance(new_rating, (int, float)):
            raise TypeError("`new_rating` must be a number.")
        
        if not (0 <= new_rating <= 5):
            raise ValueError("`new_rating` must be between 0 and 5.")
        
        self._rating.append(new_rating)

        with open("map.json", "r", encoding="utf-8") as file:
            data_new = json.load(file)
        
        for n,i in enumerate(data_new["attractions"]):
            if i["name"] == self._name:
                i["rating"] = self._rating
                data_new["attractions"][n]["rating"] = self._rating
                break
        
        with open("map.json", "w", encoding="utf-8") as file:
            json.dump(data_new, file, indent=4)
            
        st.session_state.attraction_rating = None;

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

    def darken_hex(self, hex_color: str, darkness: float = 0.8):
        hex_color = hex_color[1:]

        rgb = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
        darker = [int(channel * darkness) for channel in rgb]

        return "#{:02x}{:02x}{:02x}".format(*darker)

    def distance_to(self, point: tuple[int, int]):
        """
        Calculate the distance from the attraction's entry point to a given point by using Pythagorean theorem.

        Args:
            point (tuple[int, int]): A tuple representing the (x, y) coordinates of the point.

        Returns:
            float: The distance between the attraction's entry point and the given point.
        """

        x_1, y_1 = self.get_entry_point()
        x_2, y_2 = point

        return ((x_1 - x_2)**2 + (y_1 - y_2)**2)**0.5