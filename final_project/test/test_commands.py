from final_project.features.commands import get_chunk, exec_comands, ConfigError, CleanHist
import pytest
import final_project.features.commands as commands


def test_get_chunk(tmp_path):
    file = tmp_path / 'test.txt'

    file.write_text('hello', encoding='utf-8')
    assert list(get_chunk(str(file), 1, -1)) == ['hello']

    file.write_text('hello\ngoodbye', encoding='utf-8')
    assert list(get_chunk(str(file), 1, -1)) == ['hello\n', 'goodbye']

    file.write_text('hello\ngoodbye\nauf_widerzein', encoding='utf-8')
    assert list(get_chunk(str(file), 2, -1)) == ['hello\ngoodbye\n', 'auf_widerzein']

    file.write_text('aa\naa\naa\naa\naa\naa\naa\n', encoding='utf-8')
    assert list(get_chunk(str(file), 10, 3)) == ['aa\n'] * 7

    file.write_text('aaaaa\naa a\na\na\n a\naaaaaaa', encoding='utf-8')
    assert list(get_chunk(str(file), 3, 8)) == [
        'aaaaa\naa a\n',
        'a\na\n a\n',
        'aaaaaaa',
    ]


def test_exec_commands(monkeypatch):
    called = []

    def fake_file_chunk(paragraph: int, length: int, automatic: bool) -> None:
        called.append((paragraph, length, automatic))

    monkeypatch.setattr(commands, 'file_chunk', fake_file_chunk)

    exec_comands('/file_chunk -paragraph=30')
    assert called[-1] == (30, -1, False)

    exec_comands('/file_chunk -length=23')
    assert called[-1] == (1, 23, False)

    exec_comands('/file_chunk -y')
    assert called[-1] == (1, -1, True)

    exec_comands('/file_chunk -length=23 -y -paragraph=30')
    assert called[-1] == (30, 23, True)

    with pytest.raises(ConfigError):
        exec_comands('/q')

    with pytest.raises(CleanHist):
        exec_comands('/reset')
