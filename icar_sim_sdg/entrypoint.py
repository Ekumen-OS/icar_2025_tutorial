import os
import carb
import argparse
from typing import Callable
import pathlib


ICAR_SIM_SDG_PATH = pathlib.Path(__file__).parent.parent.resolve()
ASSETS_PATH = ICAR_SIM_SDG_PATH / "assets"

class IcarSDGSimulation:
    def __init__(self, headless: bool):
        self._sim_app = self.create_sim_app(headless=headless)

    @property
    def sim_app(self):
        return self._sim_app

    def create_sim_app(self, headless: bool) -> "SimulationApp":
        from isaacsim import SimulationApp

        sim_app = SimulationApp({"headless": headless})

        return sim_app

    def open_stage(self, stage_name: str) -> None:
        import isaacsim.core.utils.stage as stage_utils

        stage_paths = list(ASSETS_PATH.glob(f"{stage_name}/{stage_name}.usd*"))

        if not stage_paths:
            raise FileNotFoundError(f"Stage path does not exist")

        if len(stage_paths) > 1:
            raise FileNotFoundError(f"Found more than one candidate to open stage {stage_name}")

        if not stage_utils.open_stage(str(stage_paths[0])):
            raise AttributeError(f"Could not open stage at path: {stage_paths[0]}")

    def run(
        self,
        count: int,
        capture_delegate: Callable[[], None] = None,
        randomization_delegate: Callable[[], None] = None,
    ):
        for frame_number in range(count):
            carb.log_error(f"Simulation step {frame_number + 1}/{count}")
            if randomization_delegate:
                randomization_delegate()

            self.sim_app.update()

            if capture_delegate:
                capture_delegate()

    def close(self):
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
    args = parser.parse_args()

    simulation = IcarSDGSimulation(headless=args.headless)
    simulation.open_stage(args.environment)
    simulation.run(count=args.count)
    simulation.close()
