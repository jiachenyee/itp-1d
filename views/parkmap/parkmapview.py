# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

from views.view import View
from models.park import Park
from controllers.park_controller import ParkController

import streamlit as st

class ParkMapView(View):
    """
    Create the Park Map view.

    This View extracts the map from the Park, then renders it using matplotlib.
    """
    def __init__(self, park: Park, controller: ParkController):
        super().__init__()

        self._park = park
        self._controller = controller

    def render(self):
        # 1. Get the matplotlib figure of the map
        fig = self.get_map()

        # 2. Close the plot
        plt.close(fig)

        # 3. Display it on screen with streamlit's pyplot
        st.pyplot(fig, width=470)

    def generate_colors(self):
        """
        Generate the colours and boundaries for colours used on the map.

        As Matplotlib's colour system is designed for... well, real colour graphs, it handles all colours as gradients.
        We don't want that.
        
        This is how matplotlib is intended to work
        ```
        red       blue
         |---------|
        ```
        and your value can happily fall anywhere in that range and have a somewhat red-blue colour.

        But we need only the peak of the colours. Matplotlib defines allows us to define colour boundaries.
        ```
             red       blue
         |---------|---------|...
        -0.5      1.5       2.5
        ```
        This way, when the value is 1.0, it is exactly at the peak of red, and similar for 2.0, it's at the peak of blue.

        Therefore, this function computes the colours, as well as the boundary for each colour.
        
        Returns:
            tuple[str, list[float]]: (colors, boundaries). Boundaries is an array of all the boundary values.
        """
        selected_attraction = st.session_state.get("selected_attraction", None)
        
        user_location = "#0000ff" 
        field = "#C7E9B0" if selected_attraction is None else "#6E8361"
        pathways = "#FDC97CD5" if selected_attraction is None else "#82663CD4"
        selected_pathways = "#FF9F10D5"
        black = "#000000"

        if selected_attraction is not None:
            attractions, attraction_borders = zip(*[
                (x.get_color(), x.get_border_color())
                if x == selected_attraction else ("#00000067", "#00000067") 
                for x in self._park._attractions
            ])
        else:
            attractions, attraction_borders = zip(*[
                (x.get_color(), x.get_border_color()) for x in self._park._attractions
            ])

        all_colors = [user_location, field, pathways, selected_pathways] + list(attractions) + [black] + list(attraction_borders)

        boundaries = [-1.5, -0.5, 0.5, 1.5] + [99.5 + i for i in range(len(attractions) + 1)] + [199.5 + i for i in range(len(attractions) + 1)]

        return (all_colors, boundaries)

    def get_map(self):
        """
        Displays a map of the Park object using matplotlib
        """

        # 1. generate colors and boundaries
        colors, boundary = self.generate_colors()

        # 2. define the boundaries from the generated values
        boundary_norm = BoundaryNorm(
            boundaries=boundary,
            ncolors=len(colors)
        )

        # 3. fetch the data
        data = self._park.get_map_array()

        # Mark the route on pathway cells only. Value 2 already has the
        # selected-pathway highlight color in generate_colors().
        for x, y in self._controller.get_navigation_path():
            if data[y][x] == 1:
                data[y][x] = 2

        # 4. create a plot where each cell's size is 10x10
        fig, ax = plt.subplots(
            figsize=(3, 3),
            dpi=300
        )

        # 5. make the graph with the data, color map, boundary, and origin set to bottom left
        ax.imshow(
            data,
            cmap=ListedColormap(colors),
            norm=boundary_norm,
            interpolation="nearest",
            origin="lower"
        )

        # 6. some chart alignment stuff
        fig.subplots_adjust(
            left=0,
            right=1,
            bottom=0,
            top=1
        )

        # 7. remove the axis / annotations there so it looks like a cohesive map, rather than a graph
        ax.axis("off")

        return fig
