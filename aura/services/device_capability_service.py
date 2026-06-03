import platform

from models.device_profile import (
    DeviceProfile
)


class DeviceCapabilityService:
    async def detect(
        self
    ) -> DeviceProfile:
        profile = DeviceProfile()

        profile.platform = (
            platform.system()
        )

        profile.cpu_name = (
            platform.processor()
        )

        profile.cpu_cores = (
            self._cpu_count()
        )

        profile.device_type = (
            self._detect_device_type()
        )

        profile.ram_total_mb = (
            self._default_ram()
        )

        profile.ram_available_mb = (
            profile.ram_total_mb
        )

        self._apply_defaults(
            profile
        )

        return profile

    def _detect_device_type(
        self
    ) -> str:
        system = (
            platform.system()
            .lower()
        )

        if "android" in system:
            return "android"

        if "ios" in system:
            return "ios"

        return "desktop"

    def _cpu_count(
        self
    ) -> int:
        try:
            import os

            return (
                os.cpu_count()
                or 1
            )

        except Exception:
            return 1

    def _default_ram(
        self
    ) -> int:
        return 8192

    def _apply_defaults(
        self,
        profile: DeviceProfile
    ) -> None:
        if profile.is_mobile():
            profile.recommended_workers = 2

            profile.recommended_chunk_size = (
                1024 * 1024
            )

            profile.battery_powered = True

        else:
            profile.recommended_workers = 8

            profile.recommended_chunk_size = (
                8 * 1024 * 1024
            )

            profile.battery_powered = False

    async def supports_gpu(
        self
    ) -> bool:
        profile = await self.detect()

        return (
            profile.supports_hardware_acceleration
        )

    async def get_recommendations(
        self
    ) -> dict:
        profile = await self.detect()

        return {
            "workers":
                profile.recommended_workers,
            "chunk_size":
                profile.recommended_chunk_size,
            "gpu":
                profile.has_gpu_acceleration()
        }