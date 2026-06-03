import hashlib
from pathlib import Path


class FileHash:
    def sha256(
        self,
        file_path: str | Path
    ) -> str:
        hash_object = hashlib.sha256()

        path = Path(
            file_path
        )

        with open(
            path,
            "rb"
        ) as file:
            while True:
                chunk = file.read(
                    1024 * 1024
                )

                if not chunk:
                    break

                hash_object.update(
                    chunk
                )

        return (
            hash_object.hexdigest()
        )

    def md5(
        self,
        file_path: str | Path
    ) -> str:
        hash_object = hashlib.md5()

        path = Path(
            file_path
        )

        with open(
            path,
            "rb"
        ) as file:
            while True:
                chunk = file.read(
                    1024 * 1024
                )

                if not chunk:
                    break

                hash_object.update(
                    chunk
                )

        return (
            hash_object.hexdigest()
        )

    def verify_sha256(
        self,
        file_path: str | Path,
        expected_hash: str
    ) -> bool:
        return (
            self.sha256(
                file_path
            ).lower()
            ==
            expected_hash.lower()
        )

    def file_size(
        self,
        file_path: str | Path
    ) -> int:
        return Path(
            file_path
        ).stat().st_size