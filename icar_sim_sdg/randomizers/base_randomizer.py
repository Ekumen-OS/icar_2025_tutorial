from .utils import create_camera, get_camera_rp



class Randomizer:

    def __init__(self):
        self.camera, camera_prim_path = create_camera((0, 0, 2), (0, 0, 0))
        self.camera_rp = get_camera_rp(camera_prim_path, (1024, 768))

    def randomize(self):
        pass
