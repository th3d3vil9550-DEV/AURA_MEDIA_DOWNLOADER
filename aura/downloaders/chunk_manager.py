from math import ceil


class ChunkManager:
    def calculate_chunks(
        self,
        file_size: int,
        chunk_size: int
    ) -> list[tuple[int, int]]:
        if file_size <= 0:
            return []

        chunks = []

        total_chunks = ceil(
            file_size / chunk_size
        )

        for index in range(
            total_chunks
        ):
            start = (
                index * chunk_size
            )

            end = min(
                start + chunk_size - 1,
                file_size - 1
            )

            chunks.append(
                (
                    start,
                    end
                )
            )

        return chunks

    def adaptive_chunk_size(
        self,
        file_size: int
    ) -> int:
        if file_size < (
            100 * 1024 * 1024
        ):
            return 2 * 1024 * 1024

        if file_size < (
            1024 * 1024 * 1024
        ):
            return 8 * 1024 * 1024

        if file_size < (
            5 * 1024 * 1024 * 1024
        ):
            return 16 * 1024 * 1024

        return 32 * 1024 * 1024

    def calculate_parallel_workers(
        self,
        file_size: int
    ) -> int:
        if file_size < (
            100 * 1024 * 1024
        ):
            return 4

        if file_size < (
            1024 * 1024 * 1024
        ):
            return 8

        return 16

    def merge_chunk_paths(
        self,
        base_name: str,
        count: int
    ) -> list[str]:
        return [
            f"{base_name}.part{i}"
            for i in range(count)
        ]

    def validate_chunks(
        self,
        chunks: list[
            tuple[int, int]
        ]
    ) -> bool:
        if not chunks:
            return False

        previous_end = -1

        for start, end in chunks:
            if start > end:
                return False

            if start != (
                previous_end + 1
            ):
                return False

            previous_end = end

        return True