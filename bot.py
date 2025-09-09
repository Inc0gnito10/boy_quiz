import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a quiz bot {bot.user}!')

@bot.command()
async def temas(ctx):
    await ctx.send(f"""-Historia 
-Geografía
-Ciencias_Naturales
-Literatura
-Cultura_General
-Series_y_Películas
-Música
-Arte
-Pokémon
-Videojuegos
-Programación_y_Tecnología
-Anime
-Química
-Medicina
-Economía
-Ciberseguridad""")
    
@bot.command()
async def comandos(ctx):
    await ctx.send(f"""-on_ready
-hello
-temas
-generar_pregunta
-heh""")

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

Historia = [
    "¿En qué año comenzó la Segunda Guerra Mundial?"

    "¿Qué civilización construyó las pirámides de Giza?"

    "¿Qué acontecimiento marcó el inicio de la Edad Media en Europa?"

    "¿Quién fue el primer emperador del Imperio Romano?"

    "¿En qué año llegó Cristóbal Colón a América?"

    "¿Qué revolución comenzó en Francia en 1789?"

    "¿Qué muro cayó en 1989 simbolizando el fin de la Guerra Fría?"

    "¿Quién fue el líder pacifista de la independencia de India?"
]

Geografía = [

    "¿Cuál es el río más largo del mundo?"

    "¿Cuál es la montaña más alta del planeta?"

    "¿En qué continente se encuentra el desierto del Sahara?"

    "¿Qué océano es el más extenso del mundo?"

    "¿Cuál es el país más poblado del planeta?"

    "¿En qué continente se encuentra el río Amazonas?"

    "¿Qué país tiene más islas en el mundo?"

    "¿Cuál es la capital de Australia?"
]

Ciencias_Naturales = [

    "¿Cuál es la molécula portadora de la información genética?"

    "¿Cuál es el órgano más grande del cuerpo humano?"

    "¿Cómo se llama el proceso mediante el cual las plantas producen su alimento?"

    "¿Qué tipo de sangre se conoce como donador universal?"

    "¿Qué científico formuló la teoría de la relatividad?"

    "¿Cuál es la unidad de medida de la energía en el Sistema Internacional?"

    "¿Cómo se llama la fuerza que mantiene a los planetas en órbita alrededor del sol?"

    "¿Qué planeta es conocido como el “planeta rojo”?"
]

Literatura = [

    "¿Quién escribió La Divina Comedia?"

    "¿Qué obra comienza con la frase “En un lugar de la Mancha”?"

    "¿De qué país era originario William Shakespeare?"

    "¿Cómo se llama el poema épico griego atribuido a Homero que narra la guerra de Troya?"

    "¿Quién escribió Cien años de soledad?" 

    "¿Qué novela narra la historia de un científico que crea un “monstruo” humano?" 

    "¿Quién escribió Orgullo y prejuicio?" 

    "¿Cuál es la obra más conocida de Miguel de Cervantes?" 
]

Cultura_General = [

    "¿Quién pintó La noche estrellada?"

    "¿En qué país nació Leonardo da Vinci?" 

    "¿Qué escultor creó la obra El David?" 

    "¿Cómo se llama la técnica de pintar en muros húmedos usada en el Renacimiento?" 

    "¿Cuál es la capital de Canadá?" 

    "¿Qué país ganó el Mundial de Fútbol en 2022?"

    "¿Qué empresa tecnológica fue fundada por Bill Gates?" 

    "¿Cuál es el idioma más hablado del mundo por número de hablantes nativos?" 
]

Series_y_Películas = [

    "¿Cómo se llama la serie en la que aparecen personajes como Eleven y el Demogorgon?" 

    "¿Qué director filmó Jurassic Park?" 

    "¿Qué saga cinematográfica cuenta la historia de Anakin Skywalker?" 

    "¿Cómo se llama el superhéroe cuya identidad secreta es Bruce Wayne?" 

    "¿Qué película animada cuenta la historia de un león llamado Simba?" 
    
    "¿Quién dirigió la película Titanic de 1997?" 

    "¿Cómo se llama el mago protagonista de la saga creada por J. K. Rowling?" 

    "¿Qué película ganó el Óscar a mejor película en 2020?" 
]

Música = [

    "¿Quién es considerado el “Rey del Rock”?" 

    "¿Qué banda británica lanzó el álbum Abbey Road?" 

    "¿Qué cantante es conocida como la “Reina del Pop”?" 

    "¿Qué compositor alemán quedó sordo y aun así siguió creando música?" 

    "¿Qué instrumento toca normalmente un violinista?" 

    "¿De qué país es originario el género K-pop?" 

    "¿Qué artista interpretó la canción Thriller?" 

    "¿Cómo se llama el festival de música que se celebra en California y es muy famoso mundialmente?" 
]

Arte = [

    "¿Quién pintó la Mona Lisa?" 

    "¿Qué movimiento artístico impulsó Salvador Dalí?" 

    "¿Cómo se llama el pintor neerlandés que creó Los girasoles?" 

    "¿Qué escultor creó la obra El Pensador?" 

    "¿Qué artista pintó el mural Guernica?"

    "¿Cómo se llama el estilo arquitectónico de la catedral de Notre Dame de París?" 

    "¿Qué técnica artística utiliza pequeños puntos de color para formar una imagen?" 

    "¿Quién pintó la Capilla Sixtina en el Vaticano?" 
]

Pokémon = [

    "¿Cuál fue el primer Pokémon en la Pokédex?" 

    "¿Cómo se llama la evolución final de Charmander?" 
    
    "¿Qué tipo de Pokémon es Pikachu?" 

    "¿Cuál es el legendario asociado con el juego Pokémon Red?" 

    "¿Quién es el rival principal de Ash en la primera temporada del anime?" 

    "¿Qué objeto se usa para capturar Pokémon?" 

    "¿Cómo se llama el Pokémon que se considera el “número 150” en la Pokédex original?" 

    "¿Qué profesor le entrega su primer Pokémon a los entrenadores en Kanto?" 
]

Videojuegos = [

    "¿Quién es el protagonista de la saga The Legend of Zelda?" 

    "¿Cómo se llama el fontanero italiano que es la mascota de Nintendo?" 

    "¿Qué empresa desarrolló la consola PlayStation?" 

    "¿En qué videojuego aparecen los personajes Master Chief y Cortana?" 

    "¿Qué videojuego popular tiene un modo llamado Battle Royale y una caracteristica es que se puede construir?" 

    "¿Cuál es el juego de construcción con bloques lanzado en 2011 que sigue siendo muy popular?"

    "¿Cómo se llama la franquicia de terror donde aparece un oso animatrónico llamado Freddy?" 

    "¿Qué videojuego es conocido por la frase “Finish Him”?" 
]

Programación_y_Tecnología = [

    "¿Qué significa HTML en informática?" 

    "¿Qué lenguaje fue creado por Guido van Rossum en 1991?" 

    "¿Qué empresa creó el sistema operativo Windows?" 

    "¿Qué lenguaje de programación es principalmente usado para desarrollo web junto a CSS y HTML?" 

    "¿Qué dispositivo se conoce como GPU en un ordenador?"

    "¿Qué significa el término “open source”?" 

    "¿Qué compañía desarrolla el sistema operativo Android? → Google"

    "¿Cuál es el lenguaje de programación más usado para inteligencia artificial?"
    ]

Anime = [

    "¿Cómo se llama el protagonista de Naruto?"

    "¿Qué anime cuenta la historia de los “Cazadores de Titanes”?" 

    "¿Cómo se llama el saiyajin protagonista de Dragon Ball?" 

    "¿Qué personaje de One Piece sueña con ser el Rey de los Piratas?" 

    "¿Qué serie de anime presenta cartas mágicas llamadas Clow Cards?" 

    "¿Cómo se llama el detective adolescente atrapado en un cuerpo de niño?" 

    "¿En Death Note, qué objeto permite escribir la muerte de alguien?" 

    "¿Qué anime está protagonizado por estudiantes de la escuela de héroes U.A.?" 
]

Química = [

    "¿Cuál es el elemento químico cuyo símbolo es O?" 

    "¿Qué partícula subatómica tiene carga negativa?" 

    "¿Cuál es el número atómico del hidrógeno?" 

    "¿Qué científico propuso la tabla periódica moderna?" 

    "¿Qué gas exhalamos al respirar?" 

    "¿Qué sustancia da el sabor ácido a los limones?" 

    "¿Cómo es el NaCl comúnmente conocido?" 

    "¿Cuál es el metal líquido a temperatura ambiente?" 
]

Medicina = [

    "¿Cuál es el órgano encargado de bombear la sangre en el cuerpo humano?" 

    "¿Qué médico es conocido como el “padre de la medicina”?" 

    "¿Cuál es la presión arterial considerada normal en un adulto?" 

    "¿Qué enfermedad fue erradicada en 1980 gracias a la vacunación?" 

    "¿Cómo se llama la especialidad médica encargada del estudio del corazón?" 

    "¿Qué vitamina se obtiene principalmente con la exposición al sol?" 

    "¿Qué grupo sanguíneo se conoce como receptor universal?" 

    "¿Qué enfermedad afecta los niveles de glucosa en la sangre?"
]

Economía = [

    "¿Qué es el PIB?" 

    "¿Qué economista escribió La riqueza de las naciones?" 

    "¿Cómo se llama la institución que regula la moneda y las tasas de interés en un país?" 

    "¿Qué significa inflación en economía?" 

    "¿Cuál es la moneda oficial de Japón?" 

    "¿Qué organismo internacional otorga préstamos a países en crisis financiera?" 

    "¿Qué país es considerado la segunda economía más grande del mundo?" 

    "¿Cómo se llama el mercado donde se compran y venden acciones?" 
]

Ciberseguridad = [

    "¿Qué significa “phishing” en el ámbito digital?" 

    "¿Qué es un “firewall”?" 

    "¿Qué empresa creó el sistema operativo Linux?" 

    "¿Cómo se llama el software malicioso que secuestra datos a cambio de dinero?" 

    "¿Qué significa la sigla VPN?"  

    "¿Qué protocolo seguro se usa en páginas web en lugar de HTTP?" 

    "¿Qué significa “ransomware”?" 

    "¿Qué técnica consiste en adivinar contraseñas probando múltiples combinaciones?"
]

@bot.command()
async def generar_pregunta(ctx, * , pregunta:str):
    if pregunta == "cultura_general" or pregunta == "Cultura_general" or pregunta == "Cultura_General" or pregunta == "cultura_General" or pregunta == "Cultura general" or pregunta == "cultura general" or pregunta == "cultura General" or pregunta == "Cultura General":
        await ctx.send(f"Aquí tienes tu pregunta: {random.choice(Cultura_General)}")
    elif pregunta == "Geografía" or pregunta == "geografía" or pregunta == "Geografia" or "geografia":
        await ctx.send(f"{random.choice(Geografía)}")
    elif pregunta == "Ciencias_Naturales" or pregunta == "ciencias_Naturales" or pregunta == "Ciencias_naturales" or pregunta == "ciencias_naturales" or pregunta == "Ciencias Naturales" or pregunta == "Ciencias naturales" or pregunta == "ciencias Naturales" or pregunta == "ciencias naturales":
        await ctx.send(f"Aquí tienes tu pregunta: {random.choice(Ciencias_Naturales)}")
    elif pregunta == "Literatura" or pregunta == "literatura":
        await ctx.send(f"{random.choice(Literatura)}")
    elif pregunta == "Series_y_Películas" or pregunta == "series_y_Películas" or pregunta == "Series_y_películas" or pregunta == "series_y_películas" or pregunta == "Series y Películas" or pregunta == "Series y películas" or pregunta == "series y Películas" or pregunta == "series y películas":
        await ctx.send(f"Aquí tienes tu pregunta: {random.choice(Series_y_Películas)}")
    elif pregunta == "Música" or pregunta == "música" or pregunta == "musica" or pregunta == "Musica":
        await ctx.send(f"{random.choice(Música)}")
    elif pregunta == "Arte" or pregunta == "arte":
        await ctx.send(f"{random.choice(Arte)}")
    elif pregunta == "Historia" or pregunta == "historia":
        await ctx.send(f"{random.choice(Historia)}")
    elif pregunta == "Pokemon" or pregunta == "Pokémon" or pregunta == "pokémon" or pregunta == "pokemon":
        await ctx.send(f"{random.choice(Pokémon)}")
    elif pregunta == "Videojuegos" or pregunta == "videojuegos":
        await ctx.send(f"{random.choice(Videojuegos)}")
    elif pregunta == "Programación_y_Tecnología" or pregunta == "programación_y_Tecnología" or pregunta == "Programación_y_tecnología" or pregunta == "programación_y_tecnología" or pregunta == "Programación y_Tecnología" or pregunta == "Programación_y Tecnología" or pregunta == "Programación y Tecnología" or pregunta == "Programación y tecnología" or pregunta == "programación y tecnología" or pregunta == "programación y Tecnología" or pregunta == "programación y_Tecnología" or pregunta == "Programación y_tecnología" or pregunta == "programación y_tecnología" or pregunta == "Programación_y Tecnología" or pregunta == "Programación y Tecnología" or pregunta == "Programación y tecnología":
        await ctx.send(f"Aquí tienes tu pregunta: {random.choice(Programación_y_Tecnología)}")
    elif pregunta == "Anime" or pregunta == "anime":
        await ctx.send(f"{random.choice(Anime)}")
    elif pregunta == "Química" or pregunta == "Quimica" or pregunta == "química" or pregunta == "quimica":
        await ctx.send(f"{random.choice(Química)}") 
    elif pregunta == "Medicina" or pregunta == "medicina":
        await ctx.send(f"{random.choice(Medicina)}") 
    elif pregunta == "Economía" or pregunta == "Economia" or pregunta == "economía" or pregunta == "economia":
        await ctx.send(f"{random.choice(Economía)}")  
    elif pregunta == "Ciberseguridad" or pregunta == "Ciberseguridad":
        await ctx.send(f"{random.choice(Medicina)}")  
    else:
        await ctx.send("""❌ Ese tema no existe.
                       aqui el temario:
                       -Historia 
                        -Geografía
                        -Ciencias_Naturales
                        -Literatura
                        -Cultura_General
                        -Series_y_Películas
                        -Música
                        -Arte
                        -Pokémon
                        -Videojuegos
                        -Programación_y_Tecnología
                        -Anime
                        -Química
                        -Medicina
                        -Economía
                        -Ciberseguridad""")
    
 
