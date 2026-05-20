from main import History


def test_make_user_message():
    history = History(
        limit_message=10,
        limit_chars=1000,
        system_prompt='system prompt',
    )

    history.make_user_message('hello')

    assert history.get_history() == [
        {'role': 'system', 'content': 'system prompt'},
        {'role': 'user', 'content': 'hello'},
    ]


def test_make_assistant_message():
    history = History(
        limit_message=10,
        limit_chars=1000,
        system_prompt='system prompt',
    )

    history.make_assistant_message('answer')

    assert history.get_history() == [
        {'role': 'system', 'content': 'system prompt'},
        {'role': 'assistant', 'content': 'answer'},
    ]


def test_limit_message_removes_old_messages():
    history = History(
        limit_message=2,
        limit_chars=1000,
        system_prompt='system prompt',
    )

    history.make_user_message('one')
    history.make_assistant_message('two')
    history.make_user_message('three')

    assert history.get_history() == [
        {'role': 'system', 'content': 'system prompt'},
        {'role': 'assistant', 'content': 'two'},
        {'role': 'user', 'content': 'three'},
    ]


def test_limit_chars_removes_old_messages():
    history = History(
        limit_message=10,
        limit_chars=8,
        system_prompt='system prompt',
    )

    history.make_user_message('aaaa')
    history.make_assistant_message('bbbb')
    history.make_user_message('cccc')

    assert history.get_history() == [
        {'role': 'system', 'content': 'system prompt'},
        {'role': 'assistant', 'content': 'bbbb'},
        {'role': 'user', 'content': 'cccc'},
    ]
