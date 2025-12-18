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
import omni.timeline
from omni.replicator.core.functional.create import reference as f_reference

ROBOT_PATH = pathlib.Path(__file__).parent.parent.parent / "assets" / "ur10e" / "pick_animation" / "playback.usda"
FIRST_MOVING_FRAME = 80
NUM_FRAMES = 642  # Animation frames


class RobotRandomizer:
    """Randomizer for robot animation and pose."""

    def __init__(self, randomize_all_frames: bool = True) -> None:
        """Initialize the robot randomizer with animation and pose randomization.

        Args:
        ----
            randomize_all_frames: If True, randomizes animation frame and rotation on every trigger.
                If False, incrementally advances through animation frames.

        """
        self.randomize_all_frames = randomize_all_frames
        self.timeline_iface = omni.timeline.acquire_timeline_interface()
        self.current_frame = FIRST_MOVING_FRAME

        if self.randomize_all_frames:
            # Spawn robot pick animation
            self.robot = rep.create.from_usd(str(ROBOT_PATH), semantics={"class": "robot"})

            def randomize_robot_pose() -> None:
                """Randomize robot animation frame and rotation."""
                with self.robot:
                    rep.modify.timeline(rep.distribution.uniform(lower=0, upper=NUM_FRAMES), modify_type="frame")
                    rep.modify.pose(rotation_z=rep.distribution.uniform(0.0, 360.0))

            rep.randomizer.register(randomize_robot_pose)

            with rep.trigger.on_frame():
                randomize_robot_pose()
        else:
            random_rotation = np.random.uniform(0.0, 360.0)
            f_reference(
                usd_path=str(ROBOT_PATH),
                position=(0, 0, 0),
                rotation=(0, 0, random_rotation),
                semantics={"class": "robot"},
            )

    def randomize(self) -> None:
        """Apply randomization to the robot."""
        if self.randomize_all_frames:
            return
        fps = float(self.timeline_iface.get_time_codes_per_seconds())
        self.timeline_iface.set_current_time(self.current_frame / fps)
        self.current_frame += 1
        if self.current_frame >= NUM_FRAMES:
            self.current_frame = FIRST_MOVING_FRAME
