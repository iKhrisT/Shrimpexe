import discord
from discord import app_commands
from discord.ext import commands
from utils.logging import send_mod_log

class Moderation(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="kick", description="Expulsa a un miembro del servidor.")
    @app_commands.guild_only()
    @app_commands.default_permissions(kick_members=True)
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(self, interaction: discord.Interaction, member: discord.Member, reason: str = "Sin motivo especificado"):
        if member == interaction.user:
            return await interaction.response.send_message("No puedes expulsarte a ti mismo.", ephemeral=True)
        if member.top_role >= interaction.user.top_role and interaction.guild.owner_id != interaction.user.id:
            return await interaction.response.send_message("No puedes moderar a alguien con un rol igual o superior al tuyo.", ephemeral=True)
        await member.kick(reason=f"{reason} | Moderador: {interaction.user}")
        await interaction.response.send_message(f"Se expulsó a **{member}**. Motivo: {reason}", ephemeral=True)
        await send_mod_log(interaction.guild, "Miembro expulsado", f"**Usuario:** {member.mention}\n**Moderador:** {interaction.user.mention}\n**Motivo:** {reason}")

    @app_commands.command(name="ban", description="Banea a un miembro del servidor.")
    @app_commands.guild_only()
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(self, interaction: discord.Interaction, member: discord.Member, reason: str = "Sin motivo especificado"):
        if member == interaction.user:
            return await interaction.response.send_message("No puedes banearte a ti mismo.", ephemeral=True)
        if member.top_role >= interaction.user.top_role and interaction.guild.owner_id != interaction.user.id:
            return await interaction.response.send_message("No puedes moderar a alguien con un rol igual o superior al tuyo.", ephemeral=True)
        await member.ban(reason=f"{reason} | Moderador: {interaction.user}")
        await interaction.response.send_message(f"Se baneó a **{member}**. Motivo: {reason}", ephemeral=True)
        await send_mod_log(interaction.guild, "Miembro baneado", f"**Usuario:** {member} (`{member.id}`)\n**Moderador:** {interaction.user.mention}\n**Motivo:** {reason}")

    @app_commands.command(name="timeout", description="Aplica un timeout a un miembro (máximo 28 días).")
    @app_commands.guild_only()
    @app_commands.default_permissions moderate_members=True
    @app_commands.checks.has_permissions(moderate_members=True)
    async def timeout(self, interaction: discord.Interaction, member: discord.Member, minutos: app_commands.Range[int, 1, 40320], reason: str = "Sin motivo especificado"):
        if member == interaction.user:
            return await interaction.response.send_message("No puedes aplicarte un timeout a ti mismo.", ephemeral=True)
        if member.top_role >= interaction.user.top_role and interaction.guild.owner_id != interaction.user.id:
            return await interaction.response.send_message("No puedes moderar a alguien con un rol igual o superior al tuyo.", ephemeral=True)
        from datetime import timedelta
        await member.timeout(timedelta(minutes=minutos), reason=f"{reason} | Moderador: {interaction.user}")
        await interaction.response.send_message(f"Timeout aplicado a **{member}** durante {minutos} minutos. Motivo: {reason}", ephemeral=True)
        await send_mod_log(interaction.guild, "Timeout aplicado", f"**Usuario:** {member.mention}\n**Duración:** {minutos} minutos\n**Moderador:** {interaction.user.mention}\n**Motivo:** {reason}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Moderation(bot))
