from check_path import check_path
from global_items import GetConfig, GetClient
from openai.types.chat import ChatCompletionMessageParam
from collections.abc import Generator
import os

configs = GetConfig().get_config()
client = GetClient().get_client()


class ConfigError(Exception):
    pass


class CleanHist(Exception):
    pass


class UnknownCommand(Exception):
    pass


def get_chunk(path: str, paragraph: int, length: int) -> Generator:
    with open(path, 'r', encoding='utf-8') as file:
        out = ''
        paragraph_count = 0

        for line in file:
            out += line
            paragraph_count += 1

            if (not length == -1 and len(out) >= length) or (paragraph_count == paragraph):
                yield out
                paragraph_count = 0
                out = ''
        if out:
            yield out


def terminate() -> None:
    raise ConfigError


def reset() -> None:
    os.system('clear')
    raise CleanHist


def file_chunk(paragraph: int, length: int, automatic: bool) -> None:
    path = input('Введите путь до файла:')

    check_path(path)

    prompt = input('Принято. Что нужно сделать для каждого фрагмента (User Prompt)?')

    print('Принято. Начинаю обработку:')

    message_list: list[ChatCompletionMessageParam] = [{'role': 'system', 'content': prompt}]

    for chunk in get_chunk(path, paragraph, length):
        copy = message_list.copy()
        copy.append({'role': 'user', 'content': chunk})

        stream = client.chat.completions.create(
            messages=copy,
            model=configs.model,
            temperature=configs.temperature,
            stream=True,
        )

        answer = ''

        for chunk in stream:
            delta = chunk.choices[0].delta.content

            if delta is None:
                continue

            print(delta, end='', flush=True)
            answer += delta

        print()
        if not automatic:
            _ = input()


def exec_comands(income: str) -> None:

    if income[0 : len('/file_chunk')] == '/file_chunk':
        paragraph = 1
        length = -1
        automatic = False
        for flag in income.split()[1:]:
            if flag.startswith('-paragraph='):
                paragraph = int(flag.split('=')[1])
            elif flag.startswith('-length='):
                length = int(flag.split('=')[1])
            elif flag == '-y':
                automatic = True

        file_chunk(paragraph, length, automatic)
    elif income[0 : len('/q')] == '/q':
        terminate()
    elif income[0 : len('/reset')] == '/reset':
        reset()
    else:
        raise UnknownCommand('unknown command')
