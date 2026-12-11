import math
import random
from typing import List

class Solution:

    def __init__(self, radius: float, x_center: float, y_center: float):
        self.radius = radius
        self.x_center = x_center
        self.y_center = y_center

    def randPoint(self) -> List[float]:
        # Generate a random angle in radians
        theta = random.uniform(0, 2 * math.pi)
        # Generate a random radius between 0 and the circle's radius
        r = math.sqrt(random.uniform(0, 1)) * self.radius
        # Calculate the coordinates of the point
        x = self.x_center + r * math.cos(theta)
        y = self.y_center + r * math.sin(theta)
        return [x, y]
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(radius, x_center, y_center)
# param_1 = obj.randPoint()
