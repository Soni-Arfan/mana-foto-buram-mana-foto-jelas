import discord
from model import get_class
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hai(ctx):
    await ctx.send(f'Hai saya bot yg dapat memilih mana foto buram dan tidak, ketik $menu untuk menu apa saja yg bisa saya lakukan {bot.user}!')

@bot.command()
async def menu(ctx):
    await ctx.send(f'''1. klasifikasi mana foto yg buram dan tidak $cek
                       2. cara foto yg bagus $cara {bot.user}!''')

@bot.command()
async def cara(ctx):
    await ctx.send(f'''Berikut beberapa tips singkat untuk mengambil foto yang bagus dan jernih:
1. Gunakan kamera yang baik dan pencahayaan yang cukup.
2. Fokus pada subjek dan gunakan tripod untuk stabilitas.
3. Atur ISO dan gunakan mode HDR.
4. Edit foto untuk meningkatkan kualitas.
5. Gunakan resolusi yang tinggi dan hindari noise.
6. Latih dan eksperimen dengan kamera Anda.
Tips tambahan untuk smartphone:
1. Gunakan kamera belakang dan mode pro.
2. Gunakan aplikasi kamera seperti VSCO atau Lightroom.
3. Hindari zoom dan gunakan stabilisasi. {bot.user}!''')


@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

riwayat_klasifikasi = {}

@bot.command()
async def cek(ctx):
    if ctx.message.attachments:
        msg = await ctx.send("Sabar, bot sedang berkerja...")
        try:
            for attachment in ctx.message.attachments:
                file_name = attachment.filename
                file_url = attachment.url
                await attachment.save(f"./{attachment.filename}")
                prediksi, scor = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=f"./{attachment.filename}")
                scor_persen = scor * 100
                await msg.edit(content=f"Bot sudah berkerja dan ini hasilnya: {prediksi} dengan skor {scor_persen:.2f}%")
        except Exception as e:
            await msg.edit(content=f"Error: {e}")
    else:
        await ctx.send("Tidak ada gambar yang diunggah")

bot.run("token")