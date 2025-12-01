from .utils import create_camera, get_camera_rp
import omni.replicator.core as rep
import pathlib

ROBOT_PATH = (
    pathlib.Path(__file__).parent.parent.parent
    / "assets"
    / "ur10e"
    / "pick_animation"
    / "playback.usda"
)


class Randomizer:

    def __init__(self):
        self.camera, camera_prim_path = create_camera((0, 0, 2), (0, 0, 0))
        self.camera_rp = get_camera_rp(camera_prim_path, (1024, 768))
        # Table work area is (-0.75, -0.75, 0) to (0.75, 0.75, 0)

        # Spawn robot pick animation
        self.robot = rep.create.from_usd(str(ROBOT_PATH))

        with rep.trigger.on_frame():
            with self.robot:
                rep.modify.pose(rotation_z=rep.distribution.uniform(0.0, 360.0))

    def randomize(self):
        pass
