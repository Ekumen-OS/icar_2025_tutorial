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

from functools import lru_cache
from typing import Any

import yaml

CAMERA_XFORM_PRIM_PATH = "/SDG/CameraXform"
# The configuration file is always mounted in the same path by docker compose
CONFIG_FILEPATH = "/home/ubuntu/tmp_config/config.yaml"


def create_camera(camera_pose: tuple[float, float, float], look_at_pose: tuple[float, float, float]) -> tuple[Any, str]:
    """Creates a camera in the simulation environment at the specified position and orientation.

    Args:
    ----
        camera_pose (tuple[float, float, float]): The (x, y, z) coordinates for the camera's position.
        look_at_pose (tuple[float, float, float]): The (x, y, z) coordinates for the point the camera should look at.

    Returns:
    -------
        tuple: A tuple containing the camera object and its prim path as a string.

    """
    import isaacsim.core.utils.prims as prims_utils
    import omni.replicator.core as rep

    CAMERA_NAME = "Camera"

    # Create camera xform
    prims_utils.create_prim(prim_path=CAMERA_XFORM_PRIM_PATH)
    # Create camera
    camera = rep.create.camera(
        position=camera_pose,
        look_at=look_at_pose,
        parent=CAMERA_XFORM_PRIM_PATH,
        name=CAMERA_NAME,
    )
    # Camera path is hardcoded by rep.create.camera
    return camera, f"{CAMERA_XFORM_PRIM_PATH}/Camera_Xform/{CAMERA_NAME}"


def get_camera_rp(camera_path: str, resolution: tuple[int, int]) -> Any:
    """Creates a new render product for a specified camera path and resolution.

    Args:
    ----
        camera_path (str): The path to the camera in the scene.
        resolution (tuple[int, int]): The desired resolution as a tuple (width, height).

    Returns:
    -------
        RenderProduct: The created render product object with texture updates disabled.

    """
    import omni.replicator.core as rep

    camera_rp = rep.create.render_product(camera_path, resolution, force_new=True)
    camera_rp.hydra_texture.set_updates_enabled(True)
    return camera_rp


@lru_cache
def get_config(namespace: str) -> dict[str, Any]:
    """Load the configuration from the CONFIG_FILEPATH.

    Args:
    ----
        namespace: The configuration namespace to retrieve.

    Returns:
    -------
        The configuration dictionary for the given namespace.

    """
    with open(CONFIG_FILEPATH) as f:
        config: dict[str, Any] = yaml.safe_load(f) or {}
    result: dict[str, Any] = config.get(namespace, {})
    return result
