from TikTokLive import TikTokLiveClient
from TikTokLive.events import ConnectEvent, CommentEvent, GiftEvent
from config.settings import USERNAME
from storage.json_writer import save_comment, save_gift

client: TikTokLiveClient = TikTokLiveClient(unique_id=USERNAME)

@client.on(ConnectEvent)
async def on_connect(event: ConnectEvent):
    print(f"✅ Conectado a @{event.unique_id} (Room ID: {client.room_id})")

@client.on(CommentEvent)
async def on_comment(event: CommentEvent):
    print(f"{event.user.nickname} -> {event.comment}")
    save_comment(event.user.nickname, event.comment)

@client.on(GiftEvent)
async def on_gift(event: GiftEvent):
    username = event.user.nickname
    gift_name = event.gift.name
    gift_id = event.gift.id
    print(f"{username} te ha regalado un regalo {gift_name} ({gift_id}).")
    save_gift(username, gift_name, gift_id)

async def main():
    await client.start()
