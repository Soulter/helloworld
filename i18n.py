"""Reply templates keyed by AstrBot's session locale."""

DEFAULT_LOCALE = "zh-CN"

GREETINGS = {
    "zh-CN": "你好，{user_name}，你发了 {message}！",
    "en-US": "Hello, {user_name}! You sent {message}!",
}
