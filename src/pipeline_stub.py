"""
DriveSync Kenya - Starter Sensor & Frame Ingestion Stub
Contributors: Extend this module to align dashcam frames with GPS and IMU telemetry.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class RoadSample:
    timestamp_ms: int
    frame_path: str
    latitude: float
    longitude: float
    speed_kmh: float
    accel_z: Optional[float] = None  # Useful for pothole/speed-bump spike detection


def validate_sample(sample: RoadSample) -> bool:
    """Basic sanity check before adding a sample to a training batch."""
    if not sample.frame_path:
        return False
    if sample.speed_kmh < 0:
        return False
    return True


if __name__ == "__main__":
    demo = RoadSample(
        timestamp_ms=1733660000000,
        frame_path="samples/thika_road_001.jpg",
        latitude=-1.2195,
        longitude=36.8869,
        speed_kmh=42.5,
        accel_z=9.81,
    )
    print("Sample valid:", validate_sample(demo))
