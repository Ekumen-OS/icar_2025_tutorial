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

from typing import Any


class Randomizer:
    """Base randomizer class that manages multiple scene randomizers."""

    def __init__(self) -> None:
        """Initialize the randomizer with empty lists for randomizers and render products."""
        self.randomizers: list[Any] = []
        self.camera_rp: list[Any] = []

    def randomize(self) -> None:
        """Execute randomization for all registered randomizers."""
        for randomizer in self.randomizers:
            randomizer.randomize()

    def add_randomizer(self, randomizer: Any) -> None:
        """Add a randomizer to the collection.

        Args:
        ----
            randomizer: A randomizer object with optional 'randomize' method and 'camera_rp' attribute.

        """
        if hasattr(randomizer, "randomize"):
            self.randomizers.append(randomizer)
        if hasattr(randomizer, "camera_rp"):
            self.camera_rp.append(randomizer.camera_rp)

    def get_render_products(self) -> list[Any]:
        """Get all registered render products.

        Returns
        -------
            List of render products from all registered randomizers.

        """
        return self.camera_rp
