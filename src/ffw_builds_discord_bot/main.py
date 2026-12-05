import os

import discord
from discord import app_commands
from discord.ext import commands
from discord.ui import Modal
from dotenv import load_dotenv

from .cowboy_n_guns import Cowboy, PrimaryGun, Sidearm
from .modals import DISCORD_MODAL

load_dotenv()

token = os.getenv("app_id")
intents = discord.Intents.default()
intents.message_content = True

client: commands.Bot = commands.Bot(command_prefix=".", intents=intents)


@client.event
async def on_ready():
    # # Uncomment only if syncing a new slash command
    try:
        synced = await client.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"Error syncing commands: {e}")

    print(f"We have logged in as {client.user}")


# normal command with prefix .
# @client.command()
# async def ping(ctx : commands.Context):
#     await ctx.send('Pong!')


# implement slash command
@app_commands.command(name="ping", description="Bots test")
async def ping(interaction: discord.Interaction):
    latency = round(client.latency * 1000)
    await interaction.response.send_message(f"Pong Latency: {latency}ms")


@app_commands.command(name="build", description="Build a loadout with this")
async def build(interaction: discord.Interaction):
    modal = Modal(**DISCORD_MODAL)
    await interaction.response.send_modal(modal)


def main():
    client.tree.add_command(ping)
    client.tree.add_command(build)

    assert token is not None
    client.run(token)


if __name__ == "__main__":
    main()
