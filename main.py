import discord
from discord import app_commands
import os
import secrets
import datetime

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# CHANGE THIS TO YOUR DISCORD ID
ADMIN_ID = 123456789012345678

@client.event
async def on_ready():
    await tree.sync()
    print(f'Bot ready: {client.user}')

@tree.command(name="gen", description="Generate HWID key")
async def gen(interaction: discord.Interaction):
    if interaction.user.id != ADMIN_ID:
        return await interaction.response.send_message("❌ Not allowed.", ephemeral=True)
    
    key = "-".join([secrets.token_hex(4).upper() for _ in range(4)])
    expires = (datetime.datetime.now() + datetime.timedelta(days=30)).strftime("%Y-%m-%d")
    
    await interaction.response.send_message(
        f"**New Key:** `{key}`\nExpires: {expires}", 
        ephemeral=True
    )

client.run(os.getenv("DISCORD_TOKEN"))
