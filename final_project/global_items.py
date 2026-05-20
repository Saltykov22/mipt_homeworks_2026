from dotenv import load_dotenv
from dataclasses import dataclass
from pathlib import Path
from typing import Any
import os
from openai import OpenAI

import yaml


class ConfigError(Exception):
    pass


load_dotenv()


@dataclass(frozen=True)
class Config:
    model: str
    base_url: str
    api_key: str
    temperature: float
    limit_message: int
    limit_chars: int
    system_prompt: str


def validate_config(config: Config) -> None:
    if not config.model.strip():
        raise ConfigError('MODEL/model must not be empty')

    if not config.base_url.strip():
        raise ConfigError('BASE_URL/base_url must not be empty')

    if not config.api_key.strip():
        raise ConfigError('API_KEY/api_key must not be empty')

    if not 0 <= config.temperature <= 1:
        raise ConfigError('TEMP/temperature must be from 0 to 1')

    if config.limit_message <= 0:
        raise ConfigError('MAX_MESSAGES/max_history_messages must be greater than 0')

    if config.limit_chars <= 0:
        raise ConfigError('MAX_CHARS/max_history_chars must be greater than 0')


class YamlData:
    def __init__(self, path: str = 'config.yaml') -> None:
        self._data = None
        config_path = Path(path)

        if not config_path.exists():
            return

        with config_path.open('r', encoding='utf-8') as file:
            self._data = yaml.safe_load(file)

        if self._data is None:
            return

        if not isinstance(self._data, dict):
            raise ValueError('YAML config must contain a dictionary')

    def get_config(self, key_yaml: str, key_env: str, default: Any) -> Any:
        config = os.environ.get(key_env)

        if config is not None:
            return config

        if self._data is not None:
            return self._data.get(key_yaml, default)

        return default


def check_str(income: Any, name: str) -> str:
    if income:
        return str(income)
    raise ValueError(f'{str} must not be empty')


def check_float(income: Any, name: str) -> str:
    if income:
        return str(income)
    raise ValueError(f'{str} must not be empty')


def load_config(path: str = 'config.yaml') -> Config:
    yaml_data = YamlData(path)

    config = Config(
        model=str(yaml_data.get_config('model', 'MODEL', 'gemma3:270m')),
        base_url=str(yaml_data.get_config('base_url', 'BASE_URL', 'http://localhost:11434/v1/')),
        api_key=str(yaml_data.get_config('api_key', 'API_KEY', 'ollama')),
        temperature=float(yaml_data.get_config('temperature', 'TEMP', 0.7)),
        system_prompt=str(
            yaml_data.get_config(
                'system_prompt', 'SYS_PROMPT', 'отвечай четко и понятно на русском.'
            )
        ),
        limit_message=int(yaml_data.get_config('max_history_messages', 'MAX_MESSAGES', 20)),
        limit_chars=int(yaml_data.get_config('max_history_chars', 'MAX_CHARS', 1000)),
    )

    validate_config(config)
    return config


class GetConfig:
    _config = load_config()

    def get_config(self) -> Config:
        return self._config


configs = GetConfig().get_config()


class GetClient:
    _client = OpenAI(
        base_url=configs.base_url,
        api_key=configs.api_key,
    )

    def get_client(self) -> OpenAI:
        return self._client
