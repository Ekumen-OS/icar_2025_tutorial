import carb
import omni.replicator.core as rep
from omni.replicator.core.scripts.writers_default.basicwriter import BasicWriter

class BaseWriter(BasicWriter):
    def __init__(self, output_dir: str):
        super().__init__(output_dir=output_dir, rgb=True)

    def write(self, data):
        super().write(data)
