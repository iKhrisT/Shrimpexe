import os
import discord
from discord.ext import commands
from database.database import initialize_database

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("Falta la variable de entorno DISCORD_TOKEN.")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

INITIAL_EXTENSIONS = (
    "cogs.moderation",
    "cogs.warnings",
)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user} (ID: {bot.user.id})")

    activity = discord.Streaming(
        name="TV-Community",
        url="https://www.twitch.tv/tu_canal"
    )

    await bot.change_presence(
        status=discord.Status.online,
        activity=activity
    )

    print("Estado de streaming configurado.")

    try:
        synced = await bot.tree.sync()
        print(f"Comandos slash sincronizados: {len(synced)}")
    except discord.HTTPException as exc:
        print(f"No se pudieron sincronizar los comandos: {exc}")

async def main():
    initialize_database()
    async with bot:
        for extension in INITIAL_EXTENSIONS:
            await bot.load_extension(extension)
        await bot.start(TOKEN)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
