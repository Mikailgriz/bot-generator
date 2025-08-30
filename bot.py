
import discord
from logic import FusionBrainAPI
import base64
from PIL import Image
from io import BytesIO
from config import KEY, SKEY, TOKEN


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

    if message.content.startswith('$generate'):
        api = FusionBrainAPI('https://api-key.fusionbrain.ai/', KEY, SKEY)
        pipeline_id = api.get_pipeline()
        uuid = api.generate(message.content, pipeline_id)
        files = api.check_generation(uuid)[0]

        # Dekode string Base64 menjadi data biner    
        decoded_data = base64.b64decode(files)

        # Buat objek gambar menggunakan PIL
        image = Image.open(BytesIO(decoded_data))

        # Menampilkan gambar (opsional)
        image.save("decoded_image.png")  # Menyimpan gambar ke dalam memori

        await message.channel.send(file = discord.File("decoded_image.png"))
    

client.run(TOKEN)
