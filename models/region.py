# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

class Region:
    def __init__(self,
                 region_polygon_vertices: list[tuple[int, int]], 
                 coordinate_space_origin: tuple[int, int]=(0, 0)):
        if not self._validate_region_polygon_vertices(region_polygon_vertices):
            raise TypeError("Invalid perimeter_coordinates")

        

        self._region_polygon_vertices = region_polygon_vertices
        self._coordinate_space_origin = coordinate_space_origin

    def _validate_region_polygon_vertices(self, region_polygon_vertices):
        """
        Checks and validates the region_polygon_vertices.

        Args:
            region_polygon_vertices (list[dict["x": int, "y": int]]): A dictionary of {"x": x, "y": y} coordinates representing the vertices.

        Returns:
            bool: A boolean value determining if the polygon is valid or not.
        """

        return (type(region_polygon_vertices)==list) and (sum([1 if type(i)==tuple and len(i)==2 and type(i[0])==int and type(i[1])==int else 0 for i in region_polygon_vertices]) == len(region_polygon_vertices))

    def fill(self):
        """
        Get all coordinates the region.

        Returns:
            list[tuple[int, int]], list[tuple[int, int]]]: A tuple containing a list of (x, y) coordinates denoting the filled area
        """

        # 1. get bounds of scan line by retrieving the min y and min x values
        all_vertices_y_values = list(map(lambda coord: coord[1], self._region_polygon_vertices))

        min_y = min(all_vertices_y_values)
        max_y = max(all_vertices_y_values)

        coord_space_origin_x, coord_space_origin_y = self._coordinate_space_origin

        all_coordinates = []

        # 2. run the scan line down each row
        for y in range(min_y, max_y):
            # 3. find all x values that intersect an edge
            #    an edge is created by two vertices in self._region_polygon_vertices
            edges_x_values = self._get_points_with_intersection(y)

            # 4. if the edges is an odd number, something has gone horribly wrong
            #    because this is no longer a closed figure.
            if len(edges_x_values) % 2 != 0:
                raise ValueError("Intersection produced an odd number of intersection points???? this is a bug, probably.")

            # 5. every other section should be filled
            #    for example, if the values received are [0, 3, 7, 11]
            #    +-------------+
            #    | 0  1   2  3 |
            #    +-------------+
            #    we would need to connect every other gap [0 <-> 3, 7 <-> 11]
            #    +-------------+
            #    | XXXX   XXXX |
            #    +-------------+
            for index in range(0, len(edges_x_values), 2):
                x_start = edges_x_values[index]
                x_end = edges_x_values[index + 1]

                # 6. create the coordinates for all the integer 
                #    coordinates between x_start and x_end
                for x in range(x_start, x_end + 1):
                    all_coordinates.append((x + coord_space_origin_x, y + coord_space_origin_y))

        return all_coordinates

    def get_perimeter_coordinates(self):
        perimeter_coordinates = []

        vertices = self._region_polygon_vertices

        method = getattr(self, "get_raw_entry_point", None)
        if callable(method):
            entry_point = method()
        else:
            entry_point = None

        for i in range(len(vertices)):
            start = vertices[i]
            end = vertices[(i + 1) % len(vertices)] # modulo to loop back to the first element

            points = self._interpolate_coordinates(start, end)

            for x, y in points:
                if entry_point == (x, y): continue
                perimeter_coordinates.append((
                    x + self._coordinate_space_origin[0],
                    y + self._coordinate_space_origin[1]
                ))

        return perimeter_coordinates

    def _interpolate_coordinates(self, start, end):
        """
        Get all coordinates between two points

        Args:
            start (tuple[int, int]): Starting (x, y) coordinate.
            end (tuple[int, int]): Ending (x, y) coordinate.

        Returns:
            list[tuple[int, int]]: Interpolated coordinates.
        """
        x1, y1 = start
        x2, y2 = end

        points = []

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        error = dx - dy

        while True:
            points.append((x1, y1))

            if x1 == x2 and y1 == y2:
                break

            e2 = 2 * error

            if e2 > -dy:
                error -= dy
                x1 += sx

            if e2 < dx:
                error += dx
                y1 += sy

        return points
    def _get_points_with_intersection(self, scanline_y: int):
        """
        Get all the points on the perimeter of the region that intersect the Y-axis scanline. 

        It iterates through the list of all edges (defined by every two coordinate pairs,
          including the first and last pair to close the path) and checks if it intersects with the Y-axis line. 
          If it intersects, it adds the X value to an array.

        Args:
            scanline_y (int): The vertical scanline position
        
        Returns:
            list[int]: A list x coordinates
        """
        # 1. create a list to store all values of x where x intercept's an edge
        edges_x_values = []

        # 2. iterate through all possible edges -- including the edge from the last point to the first point
        for i in range(len(self._region_polygon_vertices)):
            # 3. get (x1, y1), (y1, y2) for the edge
            if i == len(self._region_polygon_vertices) - 1:
                x1, y1 = self._region_polygon_vertices[i] 
                x2, y2 = self._region_polygon_vertices[0]
            else:
                x1, y1 = self._region_polygon_vertices[i] 
                x2, y2 = self._region_polygon_vertices[i+1]

            # 4. get the y axis range of the edge
            min_y = min(y1, y2)
            max_y = max(y1, y2)

            # 5. if the scanline is not within the edge's y axis range, 
            #    exit out of this iteration and try another edge
            if not (min_y <= scanline_y < max_y): continue

            # 6. find the x coordinate when the edge intercepts with the scanline
            #    basically y=mx+c, where y is the scanline
            #    and then making x the subject to return that value
            x = x1 + ((scanline_y - y1) * (x2 - x1)) / (y2 - y1)

            # 7. round and convert x into an int
            edges_x_values.append(int(round(x)))

        # 8. sort the x values to make it easier to process for the next bit
        edges_x_values.sort()
        
        return edges_x_values

    def region_string_representation(self, entry_point=None):
        """
        Get a string representation of the region.

        | symbol | definition             |
        |--------|------------------------|
        | `#`    | filled areas           |
        | `*`    | entry point (optional) |
        
        Example:
        ```
        #########
          ######
           ####
         ##*####
        ```

        Args:
            entry_point (tuple[int, int]): The vertical scanline position
                
        Returns:
            str: A string representation of the region
        """

        # 1. get all coordinates from the fill function
        coordinates = self.fill()

        all_x_values = list(map(lambda coord: coord[0], coordinates))
        all_y_values = list(map(lambda coord: coord[1], coordinates))

        # 2. get max x, max y to create the bounds of the string render
        max_x = max(all_x_values)
        max_y = max(all_y_values)

        # 3. create a grid of spaces of column x rows
        grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

        # 4. iterate through all the coordinates and the index to "#"
        for x, y in coordinates:
            grid[y][x] = "#"

        # 5. if an entry point exists, set it to "*"
        if entry_point != None:
            grid[entry_point[1]][entry_point[0]] = "*"

        # 6. reverse the grid because the origin is at the bottom
        grid.reverse()

        # 7. join the 2d array up with new lines (for the rows) and empty string for the columns
        return "\n".join("".join(row) for row in grid) + f"\n{self._coordinate_space_origin}"

    def get_center(self):
        """
        Get the region's center point.

        Returns:
            tuple[int, int]: The (x, y) coordinates of the center point of the region.
        """
        all_vertices_x_values = list(map(lambda coord: coord[0], self._region_polygon_vertices))
        all_vertices_y_values = list(map(lambda coord: coord[1], self._region_polygon_vertices))

        average_x = sum(all_vertices_x_values) / len(self._region_polygon_vertices)
        average_y = sum(all_vertices_y_values) / len(self._region_polygon_vertices)

        return (average_x + self._coordinate_space_origin[0], average_y + self._coordinate_space_origin[1])

    def get_center_of_mass(self):
        """
        Get the center of mass of the region.

        Returns:
            tuple[float, float]: The (x, y) coordinates of the center of mass of the region.
        """
        all_coordinates = self.fill()

        if not all_coordinates:
            raise ValueError("Cannot compute center of mass for an empty region.")

        all_x = list(map(lambda coord: coord[0], all_coordinates))
        all_y = list(map(lambda coord: coord[1], all_coordinates))

        center_of_mass_x = sum(all_x) / len(all_x)
        center_of_mass_y = sum(all_y) / len(all_y)

        return (center_of_mass_x, center_of_mass_y)