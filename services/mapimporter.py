# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

import json
import streamlit as st
from models.park import Park
from models.attraction import Attraction
from models.pathway import Pathway

class MapImporter:
    """
    Handle the importing of the map either from map.json or map_template.json (if map.json is unavailable).

    This method is cached to prevent it from needing to re-run every time Streamlit refreshes the interface.
    """
    
    @staticmethod
    @st.cache_data
    def load_park() -> Park:
        """
        Load the park's information from the JSON file.
    
        Returns: 
            Park: The decoded Park value.
        """

        # 1. Get the map JSON as a dictionary object
        data = MapImporter._get_map()

        # 2. Extract the Attractions
        attractions = []
        for attraction_data in data["attractions"]:
            attractions.append(Attraction.from_json(attraction_data))

        # 3. Extract the Pathways
        pathways = []
        for pathway in data["pathways"]:
            pathways.append(Pathway.from_json(pathway))

        # 4. Return the Park
        return Park(attractions=attractions, pathway=pathways)

    @staticmethod
    def _get_map() -> dict:
        """
        Gets the persisted map file if available. If not, it creates a brand new map.
    
        Retrieves map.json if it exists, otherwise, it copies map_template.json and creates map.json.
    
        Returns: 
            dict: The map data.
        """

        # 1. Attempt to read map.json
        try:
            with open("map.json", "r", encoding="utf-8") as file:
                # 1.1. If successful, load it as a JSON dictionary
                data = json.load(file)
        # 2. If not, and the file is not found
        except FileNotFoundError:   
            # 2.1. Load the map_template.json file
            with open("map_template.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            # 2.2. Set the contents of map_template.json to map.json, thereby creating a new map.json.
            with open("map.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

        # 3. Return the final extracted JSON
        return data