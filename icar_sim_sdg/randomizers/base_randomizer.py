from .utils import create_camera, get_camera_rp
import omni.replicator.core as rep


class Randomizer:

    def __init__(self):
        self.camera, camera_prim_path = create_camera((0, 0, 2), (0, 0, 0))
        self.camera_rp = get_camera_rp(camera_prim_path, (1024, 768))
        # Table work area is (-0.75, -0.75, 0) to (0.75, 0.75, 0)

        # Add a dummy cube
        self.cube = rep.create.cube(
            semantics=[('class', 'cube')],
            position=(0.3, 0.3, 0),
            scale=0.1,
            pivot=(0, 0, -1)
        )
        with self.cube:
            rep.randomizer.color(colors=rep.distribution.uniform((0, 0, 0), (1, 1, 1)))

    def randomize(self):
        pass
