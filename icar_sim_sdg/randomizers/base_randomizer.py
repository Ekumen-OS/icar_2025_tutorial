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
