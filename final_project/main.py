from openai.types.chat import ChatCompletionMessageParam
from global_items import GetConfig, GetClient
from insert_files import insert_files
from commands import exec_comands, ConfigError, CleanHist

configs = GetConfig().get_config()

client = GetClient().get_client()


class History:
    def __init__(self, limit_message: int, limit_chars: int, system_prompt: str):
        self._limit_message = limit_message
        self._limit_chars = limit_chars
        self._history: list[ChatCompletionMessageParam] = []
        self._sum_chars: int = 0
        self._system_prompt: ChatCompletionMessageParam = {
            'role': 'system',
            'content': system_prompt,
        }

    def _remove_first_message(self) -> None:
        if isinstance(self._history[0]['content'], str):
            self._sum_chars -= len(self._history[0]['content'])
        self._history.pop(0)

    def _remove_n_chars(self, number: int) -> None:
        if isinstance(self._history[0]['content'], str):
            self._history[0]['content'] = self._history[0]['content'][number:]
            self._sum_chars -= number

    def _cut_extra(self) -> None:
        while self._sum_chars > self._limit_chars:
            if len(self._history) == 1:
                self._remove_n_chars(self._sum_chars - self._limit_chars)
            else:
                self._remove_first_message()

        while len(self._history) > self._limit_message:
            self._remove_first_message()

    def make_user_message(self, input: str) -> None:
        self._history.append({'role': 'user', 'content': input})
        self._sum_chars += len(input)

        self._cut_extra()

    def make_assistant_message(self, input: str | None) -> None:
        self._history.append({'role': 'assistant', 'content': input})
        if isinstance(input, str):
            self._sum_chars += len(input)

        self._cut_extra()

    def get_history(self) -> list[ChatCompletionMessageParam]:
        return [self._system_prompt] + self._history

    def clear(self) -> None:
        self._history.clear()
        self._sum_chars = 0


if __name__ == '__main__':
    history = History(configs.limit_message, configs.limit_chars, configs.system_prompt)

    while True:
        income = input()

        try:
            if income.startswith('/'):
                exec_comands(income)
                continue

            income = insert_files(income)

            history.make_user_message(income)

            stream = client.chat.completions.create(
                messages=history.get_history(),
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

            history.make_assistant_message(answer)
        except KeyboardInterrupt:
            print('\nЗапрос к модели прерван. Можно ввести новое сообщение.')
            continue
        except ConfigError:
            break
        except CleanHist:
            history.clear()
        except FileNotFoundError as error:
            print(error)
        except ValueError as error:
            print(error)
