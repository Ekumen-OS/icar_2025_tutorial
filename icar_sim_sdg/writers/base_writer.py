from typing import Any

from omni.replicator.core.scripts.writers_default.basicwriter import BasicWriter


class BaseWriter(BasicWriter):
    """Basic writer for RGB data capture."""

    def __init__(self, output_dir: str) -> None:
        """Initialize the base writer.

        Args:
        ----
            output_dir: Directory path where output files will be written.

        """
        super().__init__(
            output_dir=output_dir,
            rgb=True,
            semantic_segmentation=True,
            instance_segmentation=True,
            distance_to_camera=True,
            bounding_box_2d_tight=True,
            bounding_box_3d=True,
        )

    def write(self, data: dict[str, Any]) -> None:
        """Write the captured data to disk.

        Args:
        ----
            data: Dictionary containing the captured data to write.

        """
        super().write(data)
