import pytest
from final_project.checkers.check_path import check_path, check_size


def test_check_path_existing_file(tmp_path):
    file = tmp_path / 'test.txt'
    file.write_text('hello', encoding='utf-8')

    check_path(str(file))

    with pytest.raises(FileNotFoundError):
        check_path('bvfvfhjs')


def test_check_size(tmp_path):
    file = tmp_path / 'test.txt'
    file.write_text('a' * 4 * 1024 * 1024, encoding='utf-8')

    check_size(str(file))

    file.write_text('a' * 6 * 1024 * 1024, encoding='utf-8')

    with pytest.raises(ValueError):
        check_size(str(file))
