# -*- coding: UTF-8 -*-
import os
import random
from pathlib import Path
import discord
from dotenv import load_dotenv

load_dotenv()
TOKEN = (os.getenv("DISCORD_TOKEN") or "").strip()
TRIGGER_COMMAND = os.getenv("TRIGGER_COMMAND", "!癌末")
JACKPOT_COMMAND = os.getenv("JACKPOT_COMMAND", "!癌末大獎")
IMAGE_DIR = Path(os.getenv("IMAGE_DIR", "images"))
JACKPOT_IMAGE_DIR = Path(os.getenv("JACKPOT_IMAGE_DIR", "jackpot_images"))
JACKPOT_MESSAGE = os.getenv("JACKPOT_MESSAGE", "恭喜中大獎")
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".mov", ".webm"}
JACKPOT_SLOT = "__JACKPOT__"

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def get_images(folder: Path) -> list[Path]:
    if not folder.exists():
        return []
    return [
        path
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    ]

def get_random_image(folder: Path) -> Path | None:
    images = get_images(folder)
    if not images:
        return None
    return random.choice(images)

async def send_jackpot(channel: discord.abc.Messageable) -> None:
    image_path = get_random_image(JACKPOT_IMAGE_DIR)
    if image_path is None:
        await channel.send("目前大獎圖片資料夾裡沒有可用圖片。")
        return
    await channel.send(JACKPOT_MESSAGE, file=discord.File(image_path))

async def send_random_draw(channel: discord.abc.Messageable) -> None:
    normal_images = get_images(IMAGE_DIR)
    jackpot_images = get_images(JACKPOT_IMAGE_DIR)
    draw_pool: list[Path | str] = list(normal_images)
    if jackpot_images:
        draw_pool.append(JACKPOT_SLOT)
    if not draw_pool:
        await channel.send("No images available to draw.")
        return
    result = random.choice(draw_pool)
    if result == JACKPOT_SLOT:
        await send_jackpot(channel)
        return
    await channel.send(file=discord.File(result))

@client.event
async def on_ready() -> None:
    print(f"Logged in as {client.user}")
    print(f"Trigger command: {TRIGGER_COMMAND}")
    print(f"Jackpot command: {JACKPOT_COMMAND}")
    print(f"Image folder: {IMAGE_DIR.resolve()}")
    print(f"Jackpot image folder: {JACKPOT_IMAGE_DIR.resolve()}")

@client.event
async def on_message(message: discord.Message) -> None:
    if message.author.bot:
        return
    content = message.content.strip()
    if content == JACKPOT_COMMAND:
        await send_jackpot(message.channel)
        return
    if content == TRIGGER_COMMAND:
        await send_random_draw(message.channel)

if not TOKEN or TOKEN == "貼上你的_BOT_TOKEN":
    raise RuntimeError("Missing DISCORD_TOKEN. Put your real bot token in the .env file.")
client.run(TOKEN)








