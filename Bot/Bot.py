import socket as soc
import requests as req
from bs4 import BeautifulSoup
from discord.ext import commands
import discord
import config

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!",intents=intents)


@bot.event
async def on_ready():
    print(f"Bot conectado: {bot.user}")


@bot.command()
async def cmd(ctx,host:str,port:int,message:str):
    try:
        conexion = soc.socket(soc.AF_INET,soc.SOCK_STREAM)
        conexion.settimeout(5)
        conexion.connect((host,port))
        if conexion:
            client = message
            conexion.sendall(client.encode('utf-8'))
        if client.lower()=="salir":
            conexion.close()
            await ctx.send("Conexion terminada")
        try:
            datos = conexion.recv(4096)
            await ctx.send(datos.decode('utf-8',errors="replace"))
        except Exception as e:
            await ctx.send(f"Problemas con: {e}")
    except Exception as e:
        conexion.close()
        await ctx.send(f"Problemas con: {e}")


@bot.command()
async def scrap(ctx, url: str):
    try:
        response = req.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        links = []
        for link in soup.find_all('a'):
            href = link.get('href')
            if href:
                links.append(href)
        if links:
            await ctx.send(f"Resultado encontrados: {links}")
        else:
            await ctx.send("No se encontraron enlaces en esa URL.")
    except Exception as e:
        await ctx.send(f"Error al intentar scrapear: {e}")

if __name__ == "__main__":
    token = config.token
    try:
        bot.run(token)
    except Exception as e:
        print(f"Problemas con: {e}")