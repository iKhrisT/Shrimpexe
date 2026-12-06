
import os
import random
import discord

from discord.ext import commands, tasks
from database.database import initialize_database

TOKEN = os.getenv("DISCORD_TOKEN")
STREAMING_URL = os.getenv(
    "STREAMING_URL",
    "https://www.twitch.tv/"
)

if not TOKEN:
    raise RuntimeError("Falta la variable de entorno DISCORD_TOKEN.")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

INITIAL_EXTENSIONS = (
    "cogs.moderation",
    "cogs.warnings",
)

SHRIMP_FACTS = [
    "Los camarones tienen diez patas.",
    "Algunos camarones producen sonidos muy fuertes.",
    "Existen miles de especies de camarones.",
    "Algunos camarones limpian parásitos de peces.",
    "Los camarones tienen ojos compuestos.",
    "Algunas especies son bioluminiscentes.",
    "No todos los camarones viven en agua salada.",
    "Algunas especies cambian de sexo durante su vida.",
    "Los camarones son crustáceos decápodos.",
    "Algunos camarones pueden camuflarse.",
    "El camarón mantis tiene una visión extraordinaria.",
    "Algunos camarones viven en simbiosis con otros animales."
]

last_fact = None


@tasks.loop(minutes=3)
async def shrimp_status():
    global last_fact

    available_facts = [
        fact for fact in SHRIMP_FACTS
        if fact != last_fact
    ]

    fact = random.choice(available_facts)
    last_fact = fact

    activity = discord.Streaming(
        name=f"🦐 /help | {fact}",
        url=STREAMING_URL
    )

    await bot.change_presence(
        status=discord.Status.online,
        activity=activity
    )

    print(f"Nuevo estado: {fact}")


@shrimp_status.before_loop
async def before_shrimp_status():
    await bot.wait_until_ready()


@bot.event
async def on_ready():
    print(
        f"Conectado como {bot.user} "
        f"(ID: {bot.user.id})"
    )

    if not shrimp_status.is_running():
        shrimp_status.start()

    try:
        synced = await bot.tree.sync()
        print(
            f"Comandos slash sincronizados: {len(synced)}"
        )
    except discord.HTTPException as exc:
        print(f"Error sincronizando comandos: {exc}")


async def main():
    initialize_database()

    async with bot:
        for extension in INITIAL_EXTENSIONS:
            await bot.load_extension(extension)

        await bot.start(TOKEN)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
