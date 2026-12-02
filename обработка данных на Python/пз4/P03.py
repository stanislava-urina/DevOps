from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    missing = object()
    old_values = {key: settings.get(key, missing) for key in changes}

    settings.update(changes)

    try:
        yield settings
    finally:
        for key, value in old_values.items():
            if value is missing:
                settings.pop(key, None)
            else:
                settings[key] = value


settings = {"sound": 70, "mode": "normal"}

with temporary_settings(settings, sound=0, invisible=True) as active:
    assert active is settings
    assert settings["sound"] == 0
    assert settings["invisible"] is True
    settings["coins"] = 10

assert settings == {"sound": 70, "mode": "normal", "coins": 10}

settings = {"sound": None}

with temporary_settings(settings, sound=10):
    assert settings["sound"] == 10

assert settings == {"sound": None}

settings = {"sound": 70}

with temporary_settings(settings, sound=0):
    del settings["sound"]

assert settings["sound"] == 70

settings = {"sound": 70}

with temporary_settings(settings, sound=0):
    with temporary_settings(settings, sound=10):
        assert settings["sound"] == 10
    assert settings["sound"] == 0

assert settings["sound"] == 70

try:
    with temporary_settings(settings, sound=0):
        raise ValueError
except ValueError:
    pass

assert settings["sound"] == 70

with temporary_settings(settings):
    assert settings["sound"] == 70

print("Все проверки пройдены")