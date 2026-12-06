"""Reply templates keyed by AstrBot's session locale."""

DEFAULT_LOCALE = "zh-CN"

_MESSAGES = {
    "zh-CN": {
        "greeting": "你好，{user_name}，你发了 {message}！",
    },
    "en-US": {
        "greeting": "Hello, {user_name}! You sent {message}!",
    },
}


def t(key: str, locale: str = DEFAULT_LOCALE, **params: object) -> str:
    """Format a translated message, using the default locale as a fallback."""
    template = _MESSAGES.get(locale, {}).get(key)
    if template is None:
        template = _MESSAGES[DEFAULT_LOCALE][key]
    return template.format(**params)
