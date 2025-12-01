import omni.replicator.core as rep
import pathlib
import numpy as np


class Randomizer:

    def __init__(self):
        self.randomizers = []
        self.camera_rp = []

    def randomize(self):
        for randomizer in self.randomizers:
            randomizer.randomize()

    def add_randomizer(self, randomizer):
        if hasattr(randomizer, "randomize"):
            self.randomizers.append(randomizer)
        if hasattr(randomizer, "camera_rp"):
            self.camera_rp.append(randomizer.camera_rp)

    def get_render_products(self):
        return self.camera_rp
