from insert_files import insert_files


def test_insert_files(tmp_path):
    file1 = tmp_path / 'test1.txt'
    file1.write_text('hi')

    file2 = tmp_path / 'test2.txt'
    file2.write_text('sap')

    file3 = tmp_path / 'test3.txt'
    file3.write_text('whatsup')

    request = f'hhhh @::{file1}::@::{file2}:: llll @::{file3}::'

    assert insert_files(request) == 'hhhh \nhi\n\nsap\n llll \nwhatsup\n'
