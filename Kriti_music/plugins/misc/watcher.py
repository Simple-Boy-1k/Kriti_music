from pyrogram import filters
from pyrogram.types import Message

from Kriti_music import sarkar
from Kriti_music.core.call import Kriti

welcome = 20
close = 30


@sarkar.on_message(filters.video_chat_started, group=welcome)
@sarkar.on_message(filters.video_chat_ended, group=close)
async def welcome(_, message: Message):
    await Kriti.stop_stream_force(message.chat.id)
