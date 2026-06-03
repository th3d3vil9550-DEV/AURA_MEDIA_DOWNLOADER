import platform
import subprocess

from models.device_profile import (
    DeviceProfile
)


class GPUDetector:
    async def detect(
        self
    ) -> DeviceProfile:
        profile = DeviceProfile()

        try:
            system = (
                platform.system()
                .lower()
            )

            if system == "windows":
                self._detect_windows(
                    profile
                )

            elif system == "linux":
                self._detect_linux(
                    profile
                )

            elif system == "darwin":
                self._detect_macos(
                    profile
                )

        except Exception:
            pass

        profile.supports_hardware_acceleration = (
            profile.supports_nvenc
            or profile.supports_qsv
            or profile.supports_amf
        )

        return profile

    def _detect_windows(
        self,
        profile: DeviceProfile
    ) -> None:
        try:
            output = subprocess.check_output(
                [
                    "wmic",
                    "path",
                    "win32_VideoController",
                    "get",
                    "name"
                ],
                text=True
            )

            self._parse_gpu_output(
                output,
                profile
            )

        except Exception:
            pass

    def _detect_linux(
        self,
        profile: DeviceProfile
    ) -> None:
        try:
            output = subprocess.check_output(
                [
                    "lspci"
                ],
                text=True
            )

            self._parse_gpu_output(
                output,
                profile
            )

        except Exception:
            pass

    def _detect_macos(
        self,
        profile: DeviceProfile
    ) -> None:
        try:
            output = subprocess.check_output(
                [
                    "system_profiler",
                    "SPDisplaysDataType"
                ],
                text=True
            )

            self._parse_gpu_output(
                output,
                profile
            )

        except Exception:
            pass

    def _parse_gpu_output(
        self,
        output: str,
        profile: DeviceProfile
    ) -> None:
        text = output.lower()

        if "nvidia" in text:
            profile.gpu_vendor = (
                "NVIDIA"
            )
            profile.supports_nvenc = True

        elif "amd" in text or \
             "radeon" in text:
            profile.gpu_vendor = (
                "AMD"
            )
            profile.supports_amf = True

        elif "intel" in text:
            profile.gpu_vendor = (
                "Intel"
            )
            profile.supports_qsv = True

        lines = [
            line.strip()
            for line in output.splitlines()
            if line.strip()
        ]

        if len(lines) > 1:
            profile.gpu_name = (
                lines[1]
            )

    async def get_summary(
        self
    ) -> dict:
        profile = await self.detect()

        return {
            "gpu_name":
                profile.gpu_name,
            "gpu_vendor":
                profile.gpu_vendor,
            "nvenc":
                profile.supports_nvenc,
            "qsv":
                profile.supports_qsv,
            "amf":
                profile.supports_amf,
            "hardware_acceleration":
                profile.supports_hardware_acceleration
        }