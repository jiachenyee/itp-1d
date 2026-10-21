import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

from views.view import View
from models.park import Park

import streamlit as st

class ParkMapView(View):
    def __init__(self, park: Park):
        super().__init__()

        self._park = park
        self._static_map = None

    def render(self):
        fig = self.get_map()
                
        plt.close(fig)

        st.pyplot(fig, width=470)

    def set_park(self, park):
        self._park = park

    def get_park(self):
        return self._park

    def generate_colors(self):
        selected_attraction = st.session_state.get("selected_attraction", None)
        
        user_location = "#3E62E5"
        field = "#C7E9B0" if selected_attraction is None else "#6E8361"
        pathways = "#FDC97CD6"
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

    """
    displays a map of the Park object using matplotlib
    """
    def get_map(self):
        # 1. define colors
        colors, boundary = self.generate_colors()

        # 3. define the boundaries -- this just helps with the color rendering
        boundary_norm = BoundaryNorm(
            boundaries=boundary,
            ncolors=len(colors)
        )

        # 4. fetch the data
        data = self._park.get_map_array()

        # 5. create a plot where each cell's size is 10x10
        fig, ax = plt.subplots(
            figsize=(3, 3),
            dpi=300
        )

        # 6. make the graph with the data, color map, boundary, and origin set to bottom left
        ax.imshow(
            data,
            cmap=ListedColormap(colors),
            norm=boundary_norm,
            interpolation="nearest",
            origin="lower"
        )

        fig.subplots_adjust(
            left=0,
            right=1,
            bottom=0,
            top=1
        )

        # 7. remove the axis / annotations there so it looks like a cohesive map
        ax.axis("off")

        return fig
