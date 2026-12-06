import discord
from config import LOG_CHANNEL_ID

async def send_mod_log(guild: discord.Guild, title: str, description: str, color=discord.Color.orange()):
    if not LOG_CHANNEL_ID:
        return
    channel = guild.get_channel(LOG_CHANNEL_ID)
    if channel is None:
        try:
            channel = await guild.fetch_channel(LOG_CHANNEL_ID)
        except (discord.NotFound, discord.Forbidden, discord.HTTPException):
            return
    if isinstance(channel, discord.TextChannel):
        embed = discord.Embed(title=title, description=description, color=color)
        await channel.send(embed=embed)
