import omni.replicator.core as rep
import pathlib

ROBOT_PATH = (
    pathlib.Path(__file__).parent.parent.parent
    / "assets"
    / "ur10e"
    / "pick_animation"
    / "playback.usda"
)
NUM_FRAMES = 642 # Animation frames

class RobotRandomizer:

    def __init__(self):

        # Spawn robot pick animation
        self.robot = rep.create.from_usd(str(ROBOT_PATH))

        def randomize_robot_pose():
            with self.robot:
                rep.modify.timeline(rep.distribution.uniform(lower=0, upper=NUM_FRAMES), modify_type="frame")
                rep.modify.pose(rotation_z=rep.distribution.uniform(0.0, 360.0))

        rep.randomizer.register(randomize_robot_pose)

        with rep.trigger.on_frame():
            randomize_robot_pose()
