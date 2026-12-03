from pyrogram import filters
from pyrogram.types import Message

from Kriti_music import sarkar
from Kriti_music.core.call import Kriti
from Kriti_music.utils.database import is_music_playing, music_on
from Kriti_music.utils.decorators import AdminRightsCheck
from Kriti_music.utils.inline import close_markup
from Kriti_music.utils.rich_stream import set_now_playing_state
from config import BANNED_USERS


@sarkar.on_message(filters.command(["resume", "cresume"]) & filters.group & ~BANNED_USERS)
@AdminRightsCheck
async def resume_com(cli, message: Message, _, chat_id):
    if await is_music_playing(chat_id):
        return await message.reply_text(_["admin_3"])
    await music_on(chat_id)
    await Kriti.resume_stream(chat_id)
    await set_now_playing_state(chat_id, playing=True)
    await message.reply_text(
        _["admin_4"].format(message.from_user.mention), reply_markup=close_markup(_)
    )
