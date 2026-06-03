from models.device_profile import (
    DeviceProfile
)


class HardwareAcceleration:
    def get_ffmpeg_encoder(
        self,
        profile: DeviceProfile
    ) -> str:
        if profile.supports_nvenc:
            return "h264_nvenc"

        if profile.supports_qsv:
            return "h264_qsv"

        if profile.supports_amf:
            return "h264_amf"

        return "libx264"

    def get_ffmpeg_decoder(
        self,
        profile: DeviceProfile
    ) -> list[str]:
        if profile.supports_nvenc:
            return [
                "-hwaccel",
                "cuda"
            ]

        if profile.supports_qsv:
            return [
                "-hwaccel",
                "qsv"
            ]

        if profile.supports_amf:
            return [
                "-hwaccel",
                "d3d11va"
            ]

        return []

    def build_transcode_command(
        self,
        profile: DeviceProfile,
        input_file: str,
        output_file: str
    ) -> list[str]:
        command = [
            "ffmpeg",
            "-y"
        ]

        command.extend(
            self.get_ffmpeg_decoder(
                profile
            )
        )

        command.extend(
            [
                "-i",
                input_file,
                "-c:v",
                self.get_ffmpeg_encoder(
                    profile
                ),
                output_file
            ]
        )

        return command

    def is_gpu_enabled(
        self,
        profile: DeviceProfile
    ) -> bool:
        return (
            profile.supports_nvenc
            or profile.supports_qsv
            or profile.supports_amf
        )

    def recommended_workers(
        self,
        profile: DeviceProfile
    ) -> int:
        if self.is_gpu_enabled(
            profile
        ):
            return 16

        return 8

    def recommended_chunk_size(
        self,
        profile: DeviceProfile
    ) -> int:
        if profile.is_mobile():
            return (
                1024 * 1024
            )

        if self.is_gpu_enabled(
            profile
        ):
            return (
                16 * 1024 * 1024
            )

        return (
            8 * 1024 * 1024
        )