import json
import streamlit as st
from models.park import Park
from models.attraction import Attraction
from models.pathway import Pathway

class MapImporter:
    @staticmethod
    @st.cache_data
    def load_park():
        """
        Load the park's information from the JSON file.
    
        Returns: 
            Park: The decoded Park value.
        """
        data = MapImporter._get_map()
        
        attractions = []
        for attraction_data in data["attractions"]:
            attractions.append(Attraction.from_json(attraction_data))
    
        pathways = []
        for pathway in data["pathways"]:
            pathways.append(Pathway.from_json(pathway))
        
        return Park(attractions=attractions, pathway=pathways)

    @staticmethod
    def _get_map():
        """
        Gets the persisted map file if available. If not, it creates a brand new map.
    
        Retrieves map.json if it exists, otherwise, it copies map_template.json and creates map.json.
    
        Returns: 
            dict: The map data.
        """
        try:
            with open("map.json", "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            with open("map_template.json", "r", encoding="utf-8") as file:
                data = json.load(file)
            with open("map.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
    
        return data