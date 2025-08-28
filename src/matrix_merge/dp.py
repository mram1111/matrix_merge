import numpy as np
import sys
import math
np.set_printoptions(precision=3)

sys.setrecursionlimit(10**6)

def log(n):
    if n <= 0:
        return float('-inf')
    return math.log(n)

class DP:

    def __init__(self, m, n):
        self.m, self.n = m, n

        self.merge_matrix = -1 * np.ones((2, m + 1, n + 1), dtype=object)
        self.merge_matrix[0, 0, 0], self.merge_matrix[1, m, n] = 1, 1

        self.x_bounds = None
        self.y_bounds = None

        self.x, self.y = None, None
        self.path_counts = None
        self.point_counts = None

        self.remaining_paths = None
    
    def M_greater(self, x, y):
        self.merge_matrix[:, x:, :y] = 0
    
    def N_greater(self, x, y):
        self.merge_matrix[:, :x, y:] = 0

    def clear_merge_matrix(self, x, y):
        for i in range(x, self.m + 1):
            for j in range(y, self.n + 1):
                self.merge_matrix[0, i, j] = -1 if self.paths_to(i, j) else 0
        
        for i in range(x):
            for j in range(y):
                self.merge_matrix[-1, i, j] = -1 if self.paths_from(i, j) else 0

    def new_comparison(self, remaining_paths, remaining_points):

        self.x, self.y = 0, 0

        y_min, y_max = 0, self.n + 1
        while self.paths_to(self.x, y_min) == 0:
            y_min += 1
        while self.paths_to(self.y, y_max - 1) == 0:
            y_max -= 1
        self.y_bounds = y_min, y_max
        
        x_min, x_max = 0, self.m + 1
        while self.paths_to(x_min, self.y) == 0:
            x_min += 1
        while self.paths_to(x_max - 1, self.y) == 0:
            x_max -= 1
        self.x_bounds = x_min, x_max
        
        self.remaining_paths = remaining_paths
        self.path_counts = 0, 0
        self.point_counts = remaining_points, remaining_points

    def paths_to(self, x, y):
        if not (0 <= x <= self.m and 0 <= y <= self.n):
            return 0
        if self.merge_matrix[0, x, y] == -1:
            self.merge_matrix[0, x, y] = self.paths_to(x - 1, y) + self.paths_to(x, y - 1)
        return self.merge_matrix[0, x, y]
    
    def paths_from(self, x, y):
        if not (0 <= x <= self.m and 0 <= y <= self.n):
            return 0
        if self.merge_matrix[-1, x, y] == -1:
            self.merge_matrix[-1, x, y] = self.paths_from(x + 1, y) + self.paths_from(x, y + 1)
        return self.merge_matrix[-1, x, y]
    
    def get_y_bounds(self):
        if self.x >= self.m:
            return 0, self.n + 1
        y_min, y_max = self.y_bounds
        while self.paths_to(self.x, y_min) == 0:
            y_min += 1
        while self.paths_to(self.x, y_max) != 0:
            y_max += 1
        return y_min, y_max

    def get_x_bounds(self):
        if self.y >= self.n:
            return 0, self.m + 1
        x_min, x_max = self.x_bounds
        while self.paths_to(x_min, self.y) == 0:
            x_min += 1
        while self.paths_to(x_max, self.y) != 0:
            x_max += 1
        return x_min, x_max
    
    def down_move(self):

        if not self.paths_to(self.x + 1, self.y):
            return None, None, None, float('inf')
        
        path_counts = self.path_counts[0] - self.paths_to(self.x, self.y - 1)*self.paths_from(self.x, self.y), \
                      self.path_counts[1] + (self.paths_to(self.x, self.y) - self.paths_to(self.x - 1, self.y))*self.paths_from(self.x, self.y)
        y_bounds = self.get_y_bounds()
        point_counts = self.point_counts[0] + (self.y - y_bounds[0]), self.point_counts[1] - (y_bounds[1] - self.y)
        density = max(-log(path_counts[0]) - log(point_counts[0]), -log(path_counts[1]) - log(point_counts[0]))
        return path_counts, y_bounds, point_counts, density
    
    def right_move(self):

        if not self.paths_to(self.x, self.y + 1):
            return None, None, None, float('inf')
        
        path_counts = self.path_counts[0] + (self.paths_to(self.x, self.y) - self.paths_to(self.x, self.y - 1))*self.paths_from(self.x, self.y), \
                      self.path_counts[1] - self.paths_to(self.x - 1, self.y)*self.paths_from(self.x, self.y)
        x_bounds = self.get_x_bounds()
        point_counts = self.point_counts[0] - (x_bounds[1] - self.x), self.point_counts[1] + (self.x - x_bounds[0])
        density = max(-log(path_counts[0]) - log(point_counts[0]), -log(path_counts[1]) - log(point_counts[0]))
        return path_counts, x_bounds, point_counts, density
    
    def find_comparison(self):

        best_comparison_point = None
        best_path_counts = None
        best_point_counts = None
        best_density = float('inf')
        
        while True:

            D_path_counts, D_y_bounds, D_point_counts, D_density = self.down_move()
            R_path_counts, R_x_bounds, R_point_counts, R_density = self.right_move()

            if D_density <= R_density and self.paths_to(self.x + 1, self.y):
                self.x += 1
                self.path_counts, self.y_bounds, self.point_counts = D_path_counts, D_y_bounds, D_point_counts
                density = D_density
            elif R_density <= D_density and self.paths_to(self.x, self.y + 1):
                self.y += 1
                self.path_counts, self.x_bounds, self.point_counts = R_path_counts, R_x_bounds, R_point_counts
                density = R_density
            else:
                return best_comparison_point, best_path_counts, best_point_counts
            
            if density < best_density:
                best_comparison_point = self.x, self.y
                best_path_counts, best_point_counts, best_density = self.path_counts, self.point_counts, density