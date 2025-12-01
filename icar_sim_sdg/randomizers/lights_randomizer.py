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

import omni.replicator.core as rep
from randomizers.utils import get_config


class LightsRandomizer:
    """Randomizer for robot animation and pose."""

    def __init__(self) -> None:
        """Initialize the lights randomizer with animation and pose randomization."""
        lights_config = get_config("lights")

        if lights_config.get("enable_lights_randomization", False) is False:
            return

        # Get spawned lights
        self.lights = rep.get.light()

        # Configuration parameters
        self.enable_color_temperature = lights_config.get("enable_color_temperature", True)
        self.min_color = lights_config.get("min_color", [0.0, 0.0, 0.0])
        self.max_color = lights_config.get("max_color", [1.0, 1.0, 1.0])
        self.min_exposure = lights_config.get("min_exposure", 0.0)
        self.max_exposure = lights_config.get("max_exposure", 0.5)

        def randomize_lights() -> None:
            """Randomize lights attributes."""
            with self.lights:
                rep.modify.attribute("inputs:color", rep.distribution.uniform(self.min_color, self.max_color))
                rep.modify.attribute("inputs:enableColorTemperature", self.enable_color_temperature)
                rep.modify.attribute("inputs:exposure", rep.distribution.uniform(self.min_exposure, self.max_exposure))

        rep.randomizer.register(randomize_lights)

        with rep.trigger.on_frame():
            randomize_lights()
