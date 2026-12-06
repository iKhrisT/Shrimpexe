import discord
from discord import app_commands
from discord.ext import commands
from database.database import add_warning, get_warnings, clear_warnings
from utils.logging import send_mod_log

class Warnings(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="warn", description="Añade una advertencia a un miembro.")
    @app_commands.guild_only()
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    async def warn(self, interaction: discord.Interaction, member: discord.Member, reason: str):
        if member == interaction.user:
            return await interaction.response.send_message("No puedes advertirte a ti mismo.", ephemeral=True)
        warning_id = add_warning(interaction.guild_id, member.id, interaction.user.id, reason)
        await interaction.response.send_message(
            f"Advertencia **#{warning_id}** registrada para {member.mention}. Motivo: {reason}",
            ephemeral=True
        )
        await send_mod_log(interaction.guild, "Advertencia registrada", f"**Usuario:** {member.mention}\n**Moderador:** {interaction.user.mention}\n**ID:** {warning_id}\n**Motivo:** {reason}")

    @app_commands.command(name="warnings", description="Consulta las advertencias de un miembro.")
    @app_commands.guild_only()
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    async def warnings(self, interaction: discord.Interaction, member: discord.Member):
        records = get_warnings(interaction.guild_id, member.id)
        if not records:
            return await interaction.response.send_message(f"{member.mention} no tiene advertencias registradas.", ephemeral=True)
        lines = [
            f"**#{row['id']}** — {row['reason']} (moderador ID: `{row['moderator_id']}`, {row['created_at']})"
            for row in records[:15]
        ]
        embed = discord.Embed(title=f"Advertencias de {member}", description="\n".join(lines), color=discord.Color.gold())
        embed.set_footer(text=f"Total: {len(records)}")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @app_commands.command(name="clearwarnings", description="Elimina todas las advertencias de un miembro.")
    @app_commands.guild_only()
    @app_commands.default_permissions(administrator=True)
    @app_commands.checks.has_permissions(administrator=True)
    async def clearwarnings(self, interaction: discord.Interaction, member: discord.Member):
        count = clear_warnings(interaction.guild_id, member.id)
        await interaction.response.send_message(f"Se eliminaron **{count}** advertencias de {member.mention}.", ephemeral=True)
        await send_mod_log(interaction.guild, "Advertencias eliminadas", f"**Usuario:** {member.mention}\n**Administrador:** {interaction.user.mention}\n**Cantidad:** {count}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Warnings(bot))
