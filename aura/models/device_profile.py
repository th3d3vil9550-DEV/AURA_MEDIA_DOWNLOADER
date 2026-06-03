from dataclasses import dataclass
from dataclasses import field


@dataclass
class DeviceProfile:
    platform: str = "unknown"

    device_type: str = "desktop"

    cpu_name: str | None = None

    cpu_cores: int = 0

    ram_total_mb: int = 0

    ram_available_mb: int = 0

    gpu_name: str | None = None

    gpu_vendor: str | None = None

    gpu_memory_mb: int = 0

    supports_nvenc: bool = False

    supports_qsv: bool = False

    supports_amf: bool = False

    supports_hardware_acceleration: bool = False

    battery_powered: bool = False

    battery_percentage: int | None = None

    network_type: str | None = None

    storage_available_mb: int = 0

    recommended_chunk_size: int = 0

    recommended_workers: int = 0

    metadata: dict = field(
        default_factory=dict
    )

    def is_mobile(
        self
    ) -> bool:
        return self.device_type.lower() in {
            "android",
            "ios",
            "mobile",
            "tablet"
        }

    def is_desktop(
        self
    ) -> bool:
        return self.device_type.lower() in {
            "desktop",
            "laptop",
            "workstation"
        }

    def has_gpu_acceleration(
        self
    ) -> bool:
        return (
            self.supports_nvenc
            or self.supports_qsv
            or self.supports_amf
        )

    def to_dict(
        self
    ) -> dict:
        return {
            "platform": self.platform,
            "device_type": self.device_type,
            "cpu_name": self.cpu_name,
            "cpu_cores": self.cpu_cores,
            "ram_total_mb": self.ram_total_mb,
            "ram_available_mb": self.ram_available_mb,
            "gpu_name": self.gpu_name,
            "gpu_vendor": self.gpu_vendor,
            "gpu_memory_mb": self.gpu_memory_mb,
            "supports_nvenc": self.supports_nvenc,
            "supports_qsv": self.supports_qsv,
            "supports_amf": self.supports_amf,
            "supports_hardware_acceleration":
                self.supports_hardware_acceleration,
            "battery_powered":
                self.battery_powered,
            "battery_percentage":
                self.battery_percentage,
            "network_type":
                self.network_type,
            "storage_available_mb":
                self.storage_available_mb,
            "recommended_chunk_size":
                self.recommended_chunk_size,
            "recommended_workers":
                self.recommended_workers,
            "metadata":
                self.metadata
        }