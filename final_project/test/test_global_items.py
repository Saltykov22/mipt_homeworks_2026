from final_project.features.global_items import load_config


def test_load_config_without_yaml_and_env(monkeypatch, tmp_path):
    monkeypatch.delenv('MODEL', raising=False)
    monkeypatch.delenv('BASE_URL', raising=False)
    monkeypatch.delenv('API_KEY', raising=False)
    monkeypatch.delenv('TEMP', raising=False)
    monkeypatch.delenv('SYS_PROMPT', raising=False)
    monkeypatch.delenv('MAX_MESSAGES', raising=False)
    monkeypatch.delenv('MAX_CHARS', raising=False)

    config_path = tmp_path / 'missing_config.yaml'

    config = load_config(str(config_path))

    assert config.model == 'gemma3:270m'
    assert config.base_url == 'http://localhost:11434/v1/'
    assert config.api_key == 'ollama'
    assert config.temperature == 0.7
    assert config.limit_message == 20
    assert config.limit_chars == 1000
    assert config.system_prompt == 'отвечай четко и понятно на русском.'


def test_load_config_from_yaml(monkeypatch, tmp_path):
    monkeypatch.delenv('MODEL', raising=False)
    monkeypatch.delenv('BASE_URL', raising=False)
    monkeypatch.delenv('API_KEY', raising=False)
    monkeypatch.delenv('TEMP', raising=False)
    monkeypatch.delenv('SYS_PROMPT', raising=False)
    monkeypatch.delenv('MAX_MESSAGES', raising=False)
    monkeypatch.delenv('MAX_CHARS', raising=False)

    config_path = tmp_path / 'config.yaml'
    config_path.write_text(
        """
model: test-model
base_url: http://test-url/v1/
api_key: yaml-key
temperature: 0.3
system_prompt: test prompt
max_history_messages: 5
max_history_chars: 777
""",
        encoding='utf-8',
    )

    config = load_config(str(config_path))

    assert config.model == 'test-model'
    assert config.base_url == 'http://test-url/v1/'
    assert config.api_key == 'yaml-key'
    assert config.temperature == 0.3
    assert config.system_prompt == 'test prompt'
    assert config.limit_message == 5
    assert config.limit_chars == 777


def test_env_has_priority_over_yaml(monkeypatch, tmp_path):
    config_path = tmp_path / 'config.yaml'
    config_path.write_text(
        """
model: yaml-model
base_url: http://yaml-url/v1/
api_key: yaml-key
temperature: 0.3
max_history_messages: 5
max_history_chars: 777
system_prompt: yaml prompt
""",
        encoding='utf-8',
    )

    monkeypatch.setenv('MODEL', 'env-model')
    monkeypatch.setenv('BASE_URL', 'http://env-url/v1/')
    monkeypatch.setenv('API_KEY', 'env-key')
    monkeypatch.setenv('TEMP', '0.9')
    monkeypatch.setenv('MAX_MESSAGES', '10')
    monkeypatch.setenv('MAX_CHARS', '2000')
    monkeypatch.setenv('SYS_PROMPT', 'env prompt')

    config = load_config(str(config_path))

    assert config.model == 'env-model'
    assert config.base_url == 'http://env-url/v1/'
    assert config.api_key == 'env-key'
    assert config.temperature == 0.9
    assert config.limit_message == 10
    assert config.limit_chars == 2000
    assert config.system_prompt == 'env prompt'
