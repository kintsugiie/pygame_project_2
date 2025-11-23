import random
import numpy as np


class BarnsleyFern:
    def __init__(self, surface, coef, scale_x=60, scale_y=60, offset_x=300, offset_y=600):
        self.surface = surface
        self.coef = coef
        self.scale_x = scale_x
        self.scale_y = scale_y
        self.offset_x = offset_x
        self.offset_y = offset_y
        self.x = 0
        self.y = 0

    def transform(self, x, y, a, b, c, d, e, f):   # calculating a point
        m = np.array([[a, b], [c, d]])
        v = np.array([x, y])
        res = m.dot(v) + np.array([e, f])
        return res[0], res[1]

    def update(self, n_points=1000):    # create a dots and draw it
        for _ in range(n_points):
            P = random.randint(0, 100)
            if P == 0:
                params = self.coef[:6]
            elif P < 85:
                params = self.coef[6:12]
            elif P < 93:
                params = self.coef[12:18]
            else:
                params = self.coef[18:24]
            self.x, self.y = self.transform(self.x, self.y, *params)
            px = int(self.x * self.scale_x + self.offset_x)
            py = int(self.offset_y - self.y * self.scale_y)
            if 0 <= px < self.surface.get_width() and 0 <= py < self.surface.get_height():
                self.surface.set_at((px, py), (0, 255, 0))

    def reset(self):        # clear all to draw a new one
        self.x, self.y = 0, 0
        self.surface.fill((0,0,0))