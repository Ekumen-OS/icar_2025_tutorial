import pathlib

import omni.replicator.core as rep
from randomizers.utils import get_config

PROPS_PATH = pathlib.Path(__file__).parent.parent.parent / "assets" / "props"


class PropsRandomizer:
    """Randomizer for scattering props on a surface in the scene."""

    def __init__(self) -> None:
        """Initialize the props randomizer with configuration."""
        self.surface = rep.create.plane(position=(0, 0, 0), scale=0.75, visible=False)

        self.config = get_config("props")
        self.num_props = self.config.get("num_props", 10)

        self.position_range = self.config.get(
            "position_range",
            {"x": [0.0, 0.0], "y": [0.0, 0.0], "z": [1.3, 1.3]},
        )
        self.position_min, self.position_max = (
            (
                self.position_range["x"][0],
                self.position_range["y"][0],
                self.position_range["z"][0],
            ),
            (
                self.position_range["x"][1],
                self.position_range["y"][1],
                self.position_range["z"][1],
            ),
        )

        self.rotation_range = self.config.get(
            "rotation_range",
            {"z": [0.0, 360.0]},
        )
        self.rotation_min, self.rotation_max = (self.rotation_range["z"][0],), (self.rotation_range["z"][1],)
        self.usds = rep.utils.get_usd_files(str(PROPS_PATH), recursive=True)

        def randomize_props() -> None:
            """Randomize prop positions and rotations."""
            with rep.randomizer.instantiate(self.usds, size=self.num_props, semantics=[("class", "prop")]):
                rep.randomizer.scatter_2d(
                    check_for_collisions=True,
                    surface_prims=self.surface,
                )

        rep.randomizer.register(randomize_props)

        with rep.trigger.on_frame():
            randomize_props()
