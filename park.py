from attraction import *
from landmark import *

class Park:
    def __init__(attractions, landmarks, self):
        self._attractions = attractions
        self._landmarks = landmarks

    def get_attractions(self):
        return self._attractions
    
    def get_landmarks(self):
        return self._landmarks
    