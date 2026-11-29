# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from models.region import Region

# Create object Pathways, taking a Region as parameter
class Pathway(Region):

    # Initialize the Pathways object with coordinates
    def __init__(self, pathway: list[tuple[int, int]]):
        self.pathway = pathway

    def fill(self):

        filled_path = []
        for i in range(len(self.pathway)-1):
            first_point = self.pathway[i]
            next_point = self.pathway[i+1]
            filled_path += (self._interpolate_coordinates(first_point,next_point))[0:-1]
        filled_path.append(self.pathway[-1])
        return filled_path

    @staticmethod
    def from_json(json: list):
        """
        Create a Pathway objcet from a JSON dictionary object.

        Args:
            json (dict): JSON data dictionary
        """
        pathway = [(point["x"], point["y"]) for point in json]

        return Pathway(pathway)


