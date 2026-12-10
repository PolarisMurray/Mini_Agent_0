# pytest patterns

## Many inputs, one test
```python
import pytest

@pytest.mark.parametrize("text, expected", [
    ("", 1),
    ("abcd", 2),
    ("世界", 3),
])
def test_estimate_tokens(text, expected):
    assert estimate_tokens(text) == expected
```

## Expected exception
```python
def test_rejects_parent_dir():
    with pytest.raises(ValueError, match="outside"):
        safe_path("../secret.txt")
```

## Temporary files
```python
def test_write_then_read(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("hi", encoding="utf-8")
    assert f.read_text(encoding="utf-8") == "hi"
```

## Replace a dependency (no network, no real API)
```python
def test_no_api_call(monkeypatch):
    monkeypatch.setattr(module, "client", FakeClient())
    monkeypatch.setenv("API_KEY", "test")
    monkeypatch.setattr("builtins.input", lambda prompt: "n")
```

## Shared setup
```python
@pytest.fixture
def workspace(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path
```

Useful flags: `-q` quiet, `-x` stop at first failure, `-k name` run matching tests,
`--lf` rerun last failures.
