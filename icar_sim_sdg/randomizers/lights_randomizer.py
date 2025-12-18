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

import numpy as np
import omni
import omni.replicator.core as rep
from omni.replicator.core.functional.get import light as f_light
from omni.replicator.core.functional.modify import attribute as f_attribute
from pxr import Gf
from randomizers.utils import get_config


class LightsRandomizer:
    """Randomizer for scene lighting attributes."""

    def __init__(self, randomize_all_frames: bool = True) -> None:
        """Initialize the lights randomizer with lighting configuration.

        Args:
        ----
            randomize_all_frames: If True, randomizes light attributes on every trigger.
                If False, randomizes light attributes once during initialization.

        """
        lights_config = get_config("lights")

        if lights_config.get("enable_lights_randomization", False) is False:
            return

        # Configuration parameters
        self.enable_color_temperature = lights_config.get("enable_color_temperature", True)
        self.min_color = lights_config.get("min_color", [0.0, 0.0, 0.0])
        self.max_color = lights_config.get("max_color", [1.0, 1.0, 1.0])
        self.min_exposure = lights_config.get("min_exposure", 0.0)
        self.max_exposure = lights_config.get("max_exposure", 0.5)

        if randomize_all_frames:
            # Get spawned lights
            self.lights = rep.get.light()

            def randomize_lights() -> None:
                """Randomize lights attributes."""
                with self.lights:
                    rep.modify.attribute("inputs:color", rep.distribution.uniform(self.min_color, self.max_color))
                    rep.modify.attribute("inputs:enableColorTemperature", self.enable_color_temperature)
                    rep.modify.attribute(
                        "inputs:exposure", rep.distribution.uniform(self.min_exposure, self.max_exposure)
                    )

            rep.randomizer.register(randomize_lights)

            with rep.trigger.on_frame():
                randomize_lights()
        else:
            stage = omni.usd.get_context().get_stage()
            lights = f_light(stage=stage)
            for light in lights:
                f_attribute(
                    light, "inputs:color", Gf.Vec3f(*np.random.uniform(low=self.min_color, high=self.max_color))
                )
                f_attribute(light, "inputs:enableColorTemperature", self.enable_color_temperature)
                f_attribute(
                    light, "inputs:exposure", float(np.random.uniform(low=self.min_exposure, high=self.max_exposure))
                )
