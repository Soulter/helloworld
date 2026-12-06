from astrbot.api import logger
from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Context, Star

from .i18n import DEFAULT_LOCALE, GREETINGS


class MyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    async def initialize(self):
        """Run optional setup after AstrBot creates this plugin."""

    @filter.command("helloworld")
    async def helloworld(self, event: AstrMessageEvent):
        """Greet the sender and echo their message."""
        # Older AstrBot versions do not expose the session locale API.
        get_locale = getattr(self.context, "get_locale", None)
        locale = (
            await get_locale(event.unified_msg_origin) if get_locale else DEFAULT_LOCALE
        )
        message = GREETINGS.get(locale, GREETINGS[DEFAULT_LOCALE]).format(
            user_name=event.get_sender_name(),
            message=event.message_str,
        )
        logger.info("Received message chain: %s", event.get_messages())
        yield event.plain_result(message)

    async def terminate(self):
        """Run optional cleanup when AstrBot unloads or disables this plugin."""
