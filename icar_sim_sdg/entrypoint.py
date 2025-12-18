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

import argparse
import pathlib
from datetime import datetime
from typing import TYPE_CHECKING, Any, Callable

import carb

if TYPE_CHECKING:
    from isaacsim import SimulationApp

ICAR_SIM_SDG_PATH = pathlib.Path(__file__).parent.parent.resolve()
ASSETS_PATH = ICAR_SIM_SDG_PATH / "assets"


class IcarSDGSimulation:
    """Main simulation class for ICAR Synthetic Data Generation."""

    def __init__(self, headless: bool) -> None:
        """Initialize the simulation.

        Args:
        ----
            headless: Whether to run in headless mode without GUI.

        """
        self._sim_app = self.create_sim_app(headless=headless)

    @property
    def sim_app(self) -> "SimulationApp":
        """Get the simulation app instance.

        Returns
        -------
            The SimulationApp instance.

        """
        return self._sim_app

    def create_sim_app(self, headless: bool) -> "SimulationApp":
        """Create and initialize the SimulationApp.

        Args:
        ----
            headless: Whether to run in headless mode without GUI.

        Returns:
        -------
            The initialized SimulationApp instance.

        """
        from isaacsim import SimulationApp

        sim_app = SimulationApp({"headless": headless})

        if headless:
            from isaacsim.core.utils.viewports import destroy_all_viewports

            # Destroy viewports as soon as simulation starts to gain performance
            destroy_all_viewports(destroy_main_viewport=False)

        return sim_app

    def open_stage(self, stage_name: str) -> None:
        """Open a USD stage file by name.

        Args:
        ----
            stage_name: Name of the stage to open (without extension).

        Raises:
        ------
            FileNotFoundError: If no stage is found or multiple candidates exist.
            AttributeError: If the stage cannot be opened.

        """
        import isaacsim.core.utils.stage as stage_utils

        stage_paths = list(ASSETS_PATH.glob(f"{stage_name}/{stage_name}.usd*"))

        if not stage_paths:
            raise FileNotFoundError("Stage path does not exist")

        if len(stage_paths) > 1:
            raise FileNotFoundError(f"Found more than one candidate to open stage {stage_name}")

        if not stage_utils.open_stage(str(stage_paths[0])):
            raise AttributeError(f"Could not open stage at path: {stage_paths[0]}")

    # MARK: Run

    def run(
        self,
        count: int,
        capture_delegate: Callable[[], None] | None = None,
        randomization_delegate: Callable[[], None] | None = None,
    ) -> None:
        """Run the simulation for the specified number of frames.

        Args:
        ----
            count: Number of simulation frames to run.
            capture_delegate: Optional callback to capture data each frame.
            randomization_delegate: Optional callback to randomize the scene each frame.

        """
        for frame_number in range(count):
            carb.log_error(f"Simulation step {frame_number + 1}/{count}")
            if randomization_delegate:
                randomization_delegate()

            self.sim_app.update()

            if capture_delegate:
                capture_delegate()

    def close(self) -> None:
        """Close the simulation app and clean up resources."""
        self.sim_app.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ICAR SDG Simulation")
    parser.add_argument(
        "--headless",
        action="store_true",
        default=False,
        help="Run the simulation in headless mode.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of simulation steps to run.",
    )
    parser.add_argument(
        "--environment",
        choices=["simple_room"],
        default="simple_room",
        help="Select the simulation environment.",
    )
    parser.add_argument(
        "--keepalive",
        action="store_true",
        default=False,
        help="Keep the simulation running after completion.",
    )
    parser.add_argument(
        "--cosmos",
        action="store_true",
        default=False,
        help="Attach CosmosWriter for additional data output.",
    )

    args = parser.parse_args()

    simulation = IcarSDGSimulation(headless=args.headless)
    simulation.open_stage(args.environment)

    import omni.replicator.core as rep
    from randomizers import base_randomizer, camera_randomizer, lights_randomizer, props_randomizer, robot_randomizer
    from writers.base_writer import BaseWriter

    # Disable capture on play and async rendering
    carb.settings.get_settings().set("/omni/replicator/captureOnPlay", False)
    carb.settings.get_settings().set("/omni/replicator/asyncRendering", False)
    carb.settings.get_settings().set("/app/asyncRendering", False)

    randomizer = base_randomizer.Randomizer()

    cam_randomizer = camera_randomizer.CameraRandomizer(randomize_all_frames=not args.cosmos)
    robot_anim_randomizer = robot_randomizer.RobotRandomizer(randomize_all_frames=not args.cosmos)
    scene_props_randomizer = props_randomizer.PropsRandomizer(randomize_all_frames=not args.cosmos)
    scene_lights_randomizer = lights_randomizer.LightsRandomizer(randomize_all_frames=not args.cosmos)

    randomizer.add_randomizer(cam_randomizer)
    randomizer.add_randomizer(robot_anim_randomizer)
    randomizer.add_randomizer(scene_props_randomizer)
    randomizer.add_randomizer(scene_lights_randomizer)

    # Create a timestamped output folder like /output/YYYY-MM-DD_HH-MM-SS
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_base_path = pathlib.Path("/output") / timestamp
    output_base_path.mkdir(parents=True, exist_ok=True)
    carb.log_info(f"Using output directory: {output_base_path}")

    # MARK: Set up writers

    writers = []
    rep.writers.WriterRegistry.register(BaseWriter)
    writer = rep.WriterRegistry.get("BaseWriter")
    writer.initialize(output_dir=str(output_base_path / "base_writer"))
    writer.attach(randomizer.get_render_products(), trigger=None)
    writers.append(writer)

    vis_writer = rep.writers.get("DataVisualizationWriter")
    vis_writer.initialize(
        output_dir=str(output_base_path / "data_visualization_writer"),
        bounding_box_2d_tight=True,
        bounding_box_2d_tight_params={"background": "rgb"},
        bounding_box_3d=True,
        bounding_box_3d_params={"background": "rgb"},
    )
    vis_writer.attach(randomizer.get_render_products(), trigger=None)
    writers.append(vis_writer)

    # Conditionally attach CosmosWriter if --cosmos flag is provided
    if args.cosmos:
        # Enable script nodes
        carb.settings.get_settings().set_bool("/app/omni.graph.scriptnode/opt_in", True)
        backend = rep.backends.get("DiskBackend")

        backend.initialize(output_dir=output_base_path / "cosmos_writer")
        cosmos_writer = rep.writers.get("CosmosWriter")
        cosmos_writer.initialize(backend=backend, use_instance_id=False)
        cosmos_writer.attach(randomizer.get_render_products(), trigger=None)
        writers.append(cosmos_writer)

    # MARK: Step

    def step(writers: list[Any]) -> None:
        """Run a complete simulation step with data capture.

        Args:
        ----
            writers: List of writer instances to schedule for data capture.

        """
        import omni.replicator.core as rep

        for writer in writers:
            writer.schedule_write()
        # Call step, this will make the writer receive the payloads
        rep.orchestrator.step(rt_subframes=4, delta_time=1.0 / 60.0)

    simulation.run(
        count=args.count,
        capture_delegate=lambda: step(writers),
        randomization_delegate=randomizer.randomize,
    )

    if args.keepalive:
        carb.log_info("Keepalive mode enabled - simulation will run indefinitely. Press Ctrl+C to stop.")
        try:
            while True:
                simulation.sim_app.update()
        except KeyboardInterrupt:
            carb.log_info("Simulation stopped by user.")

    simulation.close()
