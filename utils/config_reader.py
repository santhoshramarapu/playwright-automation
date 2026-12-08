from config.config import settings


def get_setting(name: str, default=None):
    value = getattr(settings, name, default)
    return value if value is not None else default
