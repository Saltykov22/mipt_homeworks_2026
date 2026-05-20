from pathlib import Path

MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024


def check_path(path: str) -> None:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f'File not found: {path}')

    if not file_path.is_file():
        raise ValueError(f'Path is not a file: {path}')


def check_size(path: str) -> None:
    file_path = Path(path)

    if file_path.stat().st_size > MAX_FILE_SIZE_BYTES:
        raise ValueError('Maximum file size is 5 MB')
