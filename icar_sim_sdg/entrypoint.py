import os
import carb
import argparse
from typing import Callable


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

    def open_stage(self, stage_path: str) -> None:
        import isaacsim.core.utils.stage as stage_utils

        if not os.path.exists(stage_path):
            raise FileNotFoundError(f"Stage path does not exist: {stage_path}")

        if not stage_utils.open_stage(stage_path):
            raise AttributeError(f"Could not open stage at path: {stage_path}")

    def run(
        self,
        count: int,
        capture_delegate: Callable[[], None] = None,
        randomization_delegate: Callable[[], None] = None,
    ):
        for frame_number in range(count):
            carb.log_info(f"Simulation step {frame_number + 1}/{count}")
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
    args = parser.parse_args()

    simulation = IcarSDGSimulation(headless=args.headless)
    simulation.run(count=args.count)
    simulation.close()
