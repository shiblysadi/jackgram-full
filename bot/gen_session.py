from telethon import TelegramClient
from telethon.sessions import StringSession
import asyncio

api_id = 34289383
api_hash = "5d25161314d03e8da3f717d7c784847e"

async def main():
    async with TelegramClient(StringSession(), api_id, api_hash) as client:
        await client.start()

        session_string = client.session.save()
        print("\n✅ YOUR STRING SESSION:\n")
        print(session_string)

asyncio.run(main())