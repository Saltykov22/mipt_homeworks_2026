# GigaVibeMiptCode

Консольный ИИ-ассистент для общения с LLM через OpenAI-compatible API.

Приложение позволяет вести диалог с языковой моделью, хранит историю сообщений, ограничивает размер контекста, поддерживает конфигурацию через `config.yaml` и переменные окружения, умеет вставлять содержимое файлов в пользовательский запрос и обрабатывать большие файлы по частям.

## Основной функционал

Реализовано:

- общение с LLM через OpenAI-compatible API;
- хранение истории сообщений;
- ограничение контекста по количеству сообщений и количеству символов;
- конфигурация через `config.yaml`;
- приоритет переменных окружения над `config.yaml`;
- обработка команды `/file_chunk`;
- вставка содержимого файла в запрос через синтаксис `@::path::`;
- команда `/reset` для очистки истории;
- команда `/q` для выхода из программы;
- возможность прервать генерацию ответа сочетанием Ctrl+C;
- streaming response: ответ модели выводится постепенно во время генерации.

## Запуск

Команды нужно выполнять из корня репозитория:

```bash
python3 -m venv final_project/.venv
source final_project/.venv/bin/activate
python -m pip install -e final_project
python -m final_project.main
```

По умолчанию приложение использует `http://localhost:11434/v1/`, модель `gemma3:270m` и API-ключ `ollama`. Эти значения можно переопределить через `config.yaml` в текущей директории запуска или через переменные окружения.

Пример `config.yaml`:

```yaml
model: gemma3:270m
base_url: http://localhost:11434/v1/
api_key: ollama
temperature: 0.7
system_prompt: отвечай четко и понятно на русском.
max_history_messages: 20
max_history_chars: 1000
```

## Переменные окружения

| Переменная | Значение |
|---|---|
| `MODEL` | название модели |
| `BASE_URL` | адрес OpenAI-compatible API |
| `API_KEY` | API-ключ |
| `TEMP` | температура генерации, число от `0` до `1` |
| `SYS_PROMPT` | системный промпт |
| `MAX_MESSAGES` | максимальное количество сообщений в истории |
| `MAX_CHARS` | максимальное количество символов в истории |

## Соответствие config.yaml и переменных окружения

| `config.yaml` | Переменная окружения |
|---|---|
| `model` | `MODEL` |
| `base_url` | `BASE_URL` |
| `api_key` | `API_KEY` |
| `temperature` | `TEMP` |
| `system_prompt` | `SYS_PROMPT` |
| `max_history_messages` | `MAX_MESSAGES` |
| `max_history_chars` | `MAX_CHARS` |
