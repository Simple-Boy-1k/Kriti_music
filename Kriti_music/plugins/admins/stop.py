from pyrogram import filters
from pyrogram.types import Message

from Kriti_music import sarkar
from Kriti_music.core.call import Kriti
from Kriti_music.utils.database import set_loop
from Kriti_music.utils.decorators import AdminRightsCheck
from Kriti_music.utils.inline import close_markup
from config import BANNED_USERS


@sarkar.on_message(
    filters.command(["end", "stop", "cend", "cstop"]) & filters.group & ~BANNED_USERS
)
@AdminRightsCheck
async def stop_music(cli, message: Message, _, chat_id):
    if not len(message.command) == 1:
        return
    await Kriti.stop_stream(chat_id)
    await set_loop(chat_id, 0)
    await message.reply_text(
        _["admin_5"].format(message.from_user.mention), reply_markup=close_markup(_)
    )
