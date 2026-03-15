from telethon.sync import TelegramClient

# your API credentials
api_id = 29609282
api_hash = "3aab7921879ffd4ceae110165e15f87b"

# telegram public group username https://t.me/Flexify_updates
group = "Flexify_updates"

client = TelegramClient("telegram_session", api_id, api_hash)

client.start()

print("Fetching messages...")

with open("telegram_posts.txt", "w", encoding="utf-8") as file:

    for message in client.iter_messages(group, reverse=True):
        if message.text:
            file.write(f"ID: {message.id}\n")
            file.write(f"DATE: {message.date}\n")
            file.write(message.text)
            file.write("\n\n-------------------------\n\n")

print("Finished! Saved to telegram_posts.txt")