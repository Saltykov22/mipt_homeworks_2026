from openai import OpenAIError
from final_project.features.global_items import configs, client
from final_project.features.history import History
from final_project.features.insert_files import insert_files
from final_project.features.commands import exec_comands, ConfigError, CleanHist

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
        except OpenAIError as error:
            print(error)

