# BSD 3-Clause License
#
# Copyright (c) 2025, Ekumen Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this
#    list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its
#    contributors may be used to endorse or promote products derived from
#    this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

import pathlib

import numpy as np
import omni.replicator.core as rep
from omni.replicator.core.functional.create import plane as f_plane
from omni.replicator.core.functional.create import reference as f_reference
from omni.replicator.core.functional.randomizer import scatter_2d as f_scatter_2d
from randomizers.utils import get_config

PROPS_PATH = pathlib.Path(__file__).parent.parent.parent / "assets" / "props"


class PropsRandomizer:
    """Randomizer for scattering props on a surface in the scene."""

    def __init__(self, randomize_all_frames: bool = True) -> None:
        """Initialize the props randomizer with configuration.

        Args:
        ----
            randomize_all_frames: If True, randomizes prop positions and rotations on every trigger.
                If False, randomizes prop positions and rotations once during initialization.

        """
        self.randomize_all_frames = randomize_all_frames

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

        if self.randomize_all_frames:
            surface = rep.create.plane(position=(0, 0, 0), scale=0.75, visible=False)

            def randomize_props() -> None:
                """Randomize prop positions and rotations."""
                with rep.randomizer.instantiate(self.usds, size=self.num_props, semantics=[("class", "prop")]):
                    rep.randomizer.scatter_2d(
                        check_for_collisions=True,
                        surface_prims=surface,
                    )

            rep.randomizer.register(randomize_props)

            with rep.trigger.on_frame():
                randomize_props()
        else:
            surface = f_plane(position=(0, 0, 0), scale=0.75, visible=False)
            random_idx = np.random.randint(0, len(self.usds) - 1, size=self.num_props)
            props_prims = [f_reference(usd_path=self.usds[idx], semantics={"class": "prop"}) for idx in random_idx]
            f_scatter_2d(prims=props_prims, surface_prims=surface, check_for_collisions=True)
