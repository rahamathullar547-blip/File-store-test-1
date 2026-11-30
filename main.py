import asyncio

# Pyrogram 2.0.x creates its synchronous wrappers during import and calls
# asyncio.get_event_loop(). Python 3.14 no longer creates the main-thread
# event loop implicitly, so create it before importing Pyrogram (via bot.py).
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

from bot import Bot

Bot().run()
