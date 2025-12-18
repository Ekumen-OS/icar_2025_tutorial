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

from typing import Sequence

import carb
import isaacsim.core.utils.prims as prims_utils
import numpy as np
from pxr import Gf, Usd, UsdGeom
from randomizers.utils import get_config

from .utils import create_camera, get_camera_rp

DEFAULT_CAMERA_POSITION = (0, 0, 1)
DEFAULT_CAMERA_ROTATION = (0, 0, 0)  # in degrees
DEFAULT_CAMERA_RESOLUTION = (640, 480)


class CameraRandomizer:
    """Randomizer for camera position and orientation in the scene."""

    def __init__(self, randomize_all_frames: bool = True) -> None:
        """Initialize the camera randomizer with configuration and camera setup.

        Args:
        ----
            randomize_all_frames: If True, randomizes camera pose on every trigger.
                If False, randomizes camera pose once during initialization.

        """
        self.randomize_all_frames = randomize_all_frames

        self.config = get_config("camera")
        self.camera, camera_prim_path = create_camera(
            self.config.get("position", DEFAULT_CAMERA_POSITION),
            self.config.get("rotation", DEFAULT_CAMERA_ROTATION),
        )
        camera_resolution = self.config.get("resolution", DEFAULT_CAMERA_RESOLUTION)
        self.camera_rp = get_camera_rp(camera_prim_path, camera_resolution)
        # We don't want to move the camera but its parent transform
        camera_prim = prims_utils.get_prim_at_path(camera_prim_path)
        self.camera_xform = UsdGeom.XformCommonAPI(prims_utils.get_prim_parent(camera_prim))
        constraints = self.config.get("pose_constraints", {})
        self.look_at_pos = constraints.get("look_at", [0.0, 0.0, 0.0])
        # Room boundaries for camera position constraints
        self.room_dimensions = {
            "x_min": constraints.get("x_min", -5.0),
            "x_max": constraints.get("x_max", 5.0),
            "y_min": constraints.get("y_min", -5.0),
            "y_max": constraints.get("y_max", 5.0),
            "z_min": constraints.get("z_min", 1.3),
            "z_max": constraints.get("z_max", 5.0),
        }

        # Spherical coordinate ranges for camera positioning
        self.distance_to_target_range = self.config.get("camera_distance", [1.0, 4.5])  # in meters
        self.azimuth_range = self.config.get("camera_azimuth", [0.0, 360.0])  # in degrees
        self.altitude_range = self.config.get("camera_altitude", [0.0, 60.0])  # in degrees
        self.max_sampling_attempts = 5  # Max attempts to find valid position

        if not self.randomize_all_frames:
            self.update_camera_pose()

    def randomize(self) -> None:
        """Execute camera randomization by updating its pose."""
        if self.randomize_all_frames:
            self.update_camera_pose()

    def update_camera_pose(
        self,
    ) -> None:
        """Update camera pose to look at the target from a random position.

        Sets the camera transform with a random position and orientation facing the target.
        """
        new_camera_pos, new_camera_rot = self._get_camera_pose_towards_target()
        self.camera_xform.SetTranslate(new_camera_pos)
        self.camera_xform.SetRotate(new_camera_rot, UsdGeom.XformCommonAPI.RotationOrderXYZ)

    def _get_camera_pose_towards_target(
        self,
    ) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
        """Calculate camera orientation (roll, pitch, yaw) to look at the target position.

        Returns
        -------
            A tuple containing camera position (x, y, z) and orientation (roll, pitch, yaw) in degrees.

        """
        camera_pos = self._get_random_camera_pos()

        # Direction vector from camera to target
        dx = self.look_at_pos[0] - camera_pos[0]
        dy = self.look_at_pos[1] - camera_pos[1]
        dz = self.look_at_pos[2] - camera_pos[2]

        distance_xy = np.sqrt(dx**2 + dy**2)

        yaw = np.degrees(np.arctan2(-dy, -dx))
        pitch = np.degrees(np.arctan2(dz, distance_xy))
        roll = 0.0

        return (camera_pos, (roll, pitch, yaw))

    def _get_random_camera_pos(self) -> tuple[float, float, float]:
        """Generate a random camera position using spherical coordinates with room boundary constraints.

        Returns
        -------
            tuple[float, float, float]: (x, y, z) position in world coordinates

        """
        for attempt in range(self.max_sampling_attempts):
            # Sample spherical coordinates
            distance = np.random.uniform(self.distance_to_target_range[0], self.distance_to_target_range[1])
            azimuth = np.random.uniform(self.azimuth_range[0], self.azimuth_range[1])
            elevation = np.random.uniform(self.altitude_range[0], self.altitude_range[1])

            # Convert spherical to Cartesian coordinates
            # Azimuth is the angle in XY plane from +X axis
            # Elevation is the angle above XY plane
            azimuth_rad = np.radians(azimuth)
            elevation_rad = np.radians(elevation)

            # Calculate position relative to target
            x = self.look_at_pos[0] + distance * np.cos(elevation_rad) * np.cos(azimuth_rad)
            y = self.look_at_pos[1] + distance * np.cos(elevation_rad) * np.sin(azimuth_rad)
            z = self.look_at_pos[2] + distance * np.sin(elevation_rad)

            # Check if position is within room bounds
            if (
                self.room_dimensions["x_min"] <= x <= self.room_dimensions["x_max"]
                and self.room_dimensions["y_min"] <= y <= self.room_dimensions["y_max"]
                and self.room_dimensions["z_min"] <= z <= self.room_dimensions["z_max"]
            ):
                carb.log_info(
                    f"Camera position found after {attempt + 1} attempt(s): "
                    f"distance={distance:.2f} m, azimuth={azimuth:.1f} deg, elevation={elevation:.1f} deg"
                )
                return (x, y, z)

        carb.log_warn(f"Could not find valid position within {self.max_sampling_attempts} attempts.")
        x = np.clip(x, self.room_dimensions["x_min"], self.room_dimensions["x_max"])
        y = np.clip(y, self.room_dimensions["y_min"], self.room_dimensions["y_max"])
        z = np.clip(z, self.room_dimensions["z_min"], self.room_dimensions["z_max"])
        return (x, y, z)

    def apply_tf_to_prim(
        self,
        prim: Usd.Prim,
        translation: Sequence[float] | None = None,
        rotation: Sequence[float] | None = None,
        scale: Sequence[float] | None = None,
    ) -> None:
        """Helper method to set the prim's transform

        Args:
        ----
            prim (Usd.Prim): Prim to set its position
            translation (Sequence[float]): Prim's desired translation
            rotation (Sequence[float]): Prim's desired rotation, expressed in degrees
            scale (Sequence[float] | None): Prim's desired scale, or None to leave it as is

        """
        if not prim.GetAttribute("xformOp:translate").IsValid():
            UsdGeom.Xformable(prim).AddTranslateOp()
        if not prim.GetAttribute("xformOp:rotateXYZ").IsValid():
            UsdGeom.Xformable(prim).AddRotateXYZOp()
        if not prim.GetAttribute("xformOp:scale").IsValid():
            UsdGeom.Xformable(prim).AddScaleOp()

        if translation is not None:
            prim.GetAttribute("xformOp:translate").Set(Gf.Vec3d(*translation))
        if rotation is not None:
            prim.GetAttribute("xformOp:rotateXYZ").Set(Gf.Vec3d(*rotation))
        if scale is not None:
            prim.GetAttribute("xformOp:scale").Set(Gf.Vec3d(*scale))
