# Gera uma página para cada mod em p/<id>/index.html
# Uso: python build.py   (lê ../portfolio-src/files.json ou files.json)
import json, os, html, re

ROOT = os.path.dirname(os.path.abspath(__file__))
FILES_JSON = next(p for p in [os.path.join(ROOT, "files.json"), os.path.join(ROOT, "..", "portfolio-src", "files.json")] if os.path.exists(p))
FILES = json.load(open(FILES_JSON, encoding="utf-8"))
REL = "https://github.com/luiisaugusto4343/luisin4343-mods/releases/download/"

ICONS = {
 "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
 "door": '<path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17M3 21h18M15 12h.01"/>',
 "scroll": '<path d="M8 21h11a2 2 0 0 0 2-2v-2H10v2a2 2 0 0 1-4 0V5a2 2 0 0 0-2-2h12a2 2 0 0 1 2 2v12"/><path d="M10 7h6M10 11h6"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21 8 9l4-6 4 6z"/>',
 "pick": '<path d="M14.5 6.5 3 18l3 3L17.5 9.5"/><path d="M8 3c4 0 9 2 13 6-2-1-5-1.5-7-.5M8 3c0 0 3.5 1 5.5 3.5"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "bolt": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 "sword": '<path d="M14.5 17.5 3 6V3h3l11.5 11.5M13 19l6-6M16 16l4 4M19 21l2-2"/>',
 "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M17 11a3 3 0 1 0 0-6M22 21a6 6 0 0 0-5-6"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><path d="m16 8-2 6-6 2 2-6z"/>',
 "paper": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h4"/>',
 "diamond": '<path d="M2.7 10.3 12 21l9.3-10.7L17 3H7z"/><path d="M2.7 10.3h18.6"/>',
 "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "warn": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "dl": '<path d="M12 3v12m0 0-5-5m5 5 5-5M4 21h16"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L2 10l8-8z"/>',
 "egg": '<path d="M12 22c4.4 0 7-3.1 7-7.5S15.5 2 12 2 5 10.1 5 14.5 7.6 22 12 22z"/>',
 "home": '<path d="M3 12 12 3l9 9M5 10v10h14V10"/>',
 "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
 "skull": '<path d="M12 2a8 8 0 0 0-8 8c0 3 1.5 5 3 6v4h10v-4c1.5-1 3-3 3-6a8 8 0 0 0-8-8z"/><circle cx="9" cy="11" r="1.5"/><circle cx="15" cy="11" r="1.5"/>',
 "leaf": '<path d="M11 20A7 7 0 0 1 4 13C4 7 9 3 20 3c0 11-4 17-9 17z"/><path d="M4 21c4-6 8-9 12-11"/>',
}
def icon(n, sw=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>'

VILLAGER_SVG = '<svg viewBox="0 0 16 16" shape-rendering="crispEdges"><rect x="3" y="1" width="10" height="11" fill="#b98a6a"/><rect x="3" y="1" width="10" height="2" fill="#5a3a22"/><rect x="2" y="5" width="12" height="1" fill="#9a6d50"/><rect x="4" y="6" width="3" height="1" fill="#fff"/><rect x="9" y="6" width="3" height="1" fill="#fff"/><rect x="5" y="6" width="1" height="1" fill="#2f7a3a"/><rect x="10" y="6" width="1" height="1" fill="#2f7a3a"/><rect x="7" y="6" width="2" height="5" fill="#9a6d50"/><rect x="5" y="11" width="6" height="1" fill="#7a4f36"/><rect x="2" y="12" width="12" height="4" fill="#4b8a3c"/><rect x="7" y="12" width="2" height="4" fill="#3a6e2f"/></svg>'
PVP_SVG = '<svg viewBox="0 0 16 16" shape-rendering="crispEdges"><g fill="#8ff3ff"><rect x="12" y="1" width="3" height="1"/><rect x="11" y="2" width="3" height="1"/><rect x="10" y="3" width="3" height="1"/><rect x="9" y="4" width="3" height="1"/><rect x="8" y="5" width="3" height="1"/><rect x="7" y="6" width="3" height="1"/><rect x="6" y="7" width="3" height="1"/></g><g fill="#4bd8f0"><rect x="14" y="1" width="1" height="2"/><rect x="13" y="2" width="1" height="2"/><rect x="12" y="3" width="1" height="2"/><rect x="11" y="4" width="1" height="2"/><rect x="10" y="5" width="1" height="2"/><rect x="9" y="6" width="1" height="2"/></g><rect x="3" y="8" width="5" height="1" fill="#6b4a26"/><rect x="5" y="9" width="1" height="3" fill="#6b4a26"/><rect x="4" y="10" width="1" height="2" fill="#4a3018"/><rect x="2" y="12" width="3" height="3" fill="#4a3018"/><rect x="3" y="13" width="1" height="1" fill="#8a6a3a"/><rect x="5" y="8" width="2" height="2" fill="#4bd8f0"/></svg>'

GOODS_SVG = '<svg viewBox="0 0 32 20" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges"><defs><linearGradient id="gtsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b1d5e"/><stop offset=".45" stop-color="#e0567a"/><stop offset=".8" stop-color="#ffb35c"/><stop offset="1" stop-color="#ffd98a"/></linearGradient></defs><rect width="32" height="20" fill="url(#gtsky)"/><rect x="14" y="9" width="5" height="5" fill="#fff1b8"/><rect x="13" y="10" width="7" height="3" fill="#ffe28a"/><rect x="3" y="3" width="1" height="1" fill="#fff"/><rect x="25" y="2" width="1" height="1" fill="#fff"/><rect x="28" y="5" width="1" height="1" fill="#fff"/><rect x="8" y="1" width="1" height="1" fill="#fff"/><rect x="4" y="6" width="6" height="1" fill="#ffd0e0" opacity=".7"/><rect x="21" y="5" width="7" height="1" fill="#ffd0e0" opacity=".7"/><path d="M0 14h4v-1h3v1h5v-1h3v2h6v-1h4v-1h3v1h4v6H0z" fill="#5a2f4a"/><path d="M0 16h6v-1h5v1h7v-1h5v1h9v4H0z" fill="#2e4a2a"/><rect x="5" y="10" width="1" height="5" fill="#3a2414"/><rect x="3" y="7" width="5" height="4" fill="#2f6b2c"/><rect x="26" y="11" width="1" height="4" fill="#3a2414"/><rect x="24" y="8" width="5" height="4" fill="#2f6b2c"/><rect x="0" y="18" width="32" height="2" fill="#20361e"/></svg>'

DREAMS_PT = ["Jardim Lúcido","Deserto de Vidro","Floresta Invertida","Mar de Nuvens","Biblioteca sem Fim","Relógio Partido","Memória Afogada","Cidade Adormecida","Circo do Vazio","Espelho Estilhaçado","Bosque dos Sussurros","Labirinto Carmesim","Ilhas do Esquecimento","Catedral da Chuva","Quarto Gigante","Ferrovia Impossível","Oceano de Estrelas","Vale sem Som","Palácio da Lua","Núcleo do Pesadelo"]
DREAMS_EN = ["Lucid Garden","Glass Desert","Inverted Forest","Sea of Clouds","Endless Library","Broken Clock","Drowned Memory","Sleeping City","Void Circus","Shattered Mirror","Whispering Grove","Crimson Labyrinth","Isles of Forgetting","Cathedral of Rain","Giant Bedroom","Impossible Railway","Ocean of Stars","Soundless Valley","Moon Palace","Nightmare Core"]
DREAMS_ES = ["Jardín Lúcido","Desierto de Cristal","Bosque Invertido","Mar de Nubes","Biblioteca sin Fin","Reloj Roto","Memoria Ahogada","Ciudad Dormida","Circo del Vacío","Espejo Estallado","Bosque de los Susurros","Laberinto Carmesí","Islas del Olvido","Catedral de la Lluvia","Habitación Gigante","Ferrocarril Imposible","Océano de Estrellas","Valle sin Sonido","Palacio de la Luna","Núcleo de la Pesadilla"]

def F(i, pt, en, es): return {"i": i, "pt": pt, "en": en, "es": es}

PROJECTS = [
 dict(id="entresonho", name="Entresonho", sub="Dream Dimensions", accent="#a78bfa", art=dict(img="img/entresonho.webp", cover=True),
  t=dict(
   pt=dict(tag="20 dimensões de sonho", h="Durma. Sonhe.<br><span class='gtext'>Não olhe para trás.</span>", d="Deite na cama e acorde em uma de vinte dimensões oníricas, cada uma com sua própria atmosfera, mistérios e um criador desconhecido. Junte os fragmentos e descubra o que existe entre o sono e o despertar."),
   en=dict(tag="20 dream dimensions", h="Sleep. Dream.<br><span class='gtext'>Don't look behind you.</span>", d="Lie down and wake up in one of twenty dream dimensions, each with its own atmosphere, mysteries and an unknown creator. Collect the fragments and find out what lies between sleep and waking."),
   es=dict(tag="20 dimensiones de sueño", h="Duerme. Sueña.<br><span class='gtext'>No mires atrás.</span>", d="Acuéstate y despierta en una de veinte dimensiones oníricas, cada una con su propia atmósfera, misterios y un creador desconocido. Reúne los fragmentos y descubre lo que hay entre el sueño y el despertar.")),
  stats=[("20", dict(pt="dimensões", en="dimensions", es="dimensiones")), ("20", dict(pt="fragmentos de história", en="story fragments", es="fragmentos de historia")), ("🛏️", dict(pt="entre dormindo na cama", en="enter by sleeping in a bed", es="entra durmiendo en la cama"))],
  feats=[F("moon", ("20 mundos de sonho","Do Jardim Lúcido ao Núcleo do Pesadelo, cada dimensão tem visual e clima únicos."),("20 dream worlds","From the Lucid Garden to the Nightmare Core, every dimension has its own look and mood."),("20 mundos de sueño","Del Jardín Lúcido al Núcleo de la Pesadilla, cada dimensión tiene su propio estilo y clima.")),
         F("scroll", ("Uma história escondida","Encontre 20 fragmentos e descubra quem criou cada sonho — e por que ninguém consegue acordar."),("A hidden story","Find 20 fragments and learn who created each dream — and why nobody can wake up."),("Una historia oculta","Encuentra 20 fragmentos y descubre quién creó cada sueño — y por qué nadie puede despertar.")),
         F("door", ("Entrar e sair dormindo","Durma para entrar no Entresonho e acorde na sua cama — às vezes com algo vindo junto."),("Sleep in, wake out","Sleep to enter the Dreambetween and wake up in your bed — sometimes with something following you."),("Entra y sal durmiendo","Duerme para entrar al Entresueño y despierta en tu cama — a veces con algo siguiéndote.")),
         F("eye", ("Clima de mistério","Mensagens estranhas ao adormecer e despertar deixam tudo mais inquietante."),("Eerie atmosphere","Strange messages when you fall asleep and wake make everything more unsettling."),("Atmósfera inquietante","Mensajes extraños al dormir y despertar lo hacen todo más inquietante."))],
  extra=dict(t=dict(pt="As 20 dimensões",en="The 20 dimensions",es="Las 20 dimensiones"), chips=dict(pt=DREAMS_PT,en=DREAMS_EN,es=DREAMS_ES))),

 dict(id="novos-minerios", name="Novos Minérios", sub="New Ores", accent="#22d3ee", art=dict(img="img/novosminerios.webp", bg="#0b0b10"),
  t=dict(
   pt=dict(tag="Pironita, Aquarita e Umbrálio", h="Três minérios.<br><span class='gtext'>Três poderes.</span>", d="Explore as cavernas em busca de Pironita, Aquarita e Umbrálio. Cada minério tem geração própria, equipamento completo e uma ferramenta especial com poder exclusivo."),
   en=dict(tag="Pyronite, Aquarite and Umbralium", h="Three ores.<br><span class='gtext'>Three powers.</span>", d="Explore caves looking for Pyronite, Aquarite and Umbralium. Each ore has its own generation, a full gear set and a special tool with a unique power."),
   es=dict(tag="Pironita, Aquarita y Umbralio", h="Tres minerales.<br><span class='gtext'>Tres poderes.</span>", d="Explora las cuevas en busca de Pironita, Aquarita y Umbralio. Cada mineral tiene su propia generación, equipo completo y una herramienta especial con un poder exclusivo.")),
  stats=[("3", dict(pt="minérios novos", en="new ores", es="minerales nuevos")), ("39", dict(pt="blocos e itens", en="blocks and items", es="bloques y objetos")), ("3", dict(pt="armas especiais", en="special weapons", es="armas especiales"))],
  feats=[F("bolt", ("Pironita 🔥","Minério de fogo com espadas, ferramentas, armadura e o Martelo Vulcânico."),("Pyronite 🔥","A fire ore with swords, tools, armor and the Volcanic Hammer."),("Pironita 🔥","Mineral de fuego con espadas, herramientas, armadura y el Martillo Volcánico.")),
         F("gem", ("Aquarita 🌊","Minério das águas com equipamento completo e o Cetro das Marés."),("Aquarite 🌊","A water ore with a full gear set and the Tide Scepter."),("Aquarita 🌊","Mineral del agua con equipo completo y el Cetro de las Mareas.")),
         F("moon", ("Umbrálio 🌑","O minério das sombras, com armadura própria e a Lâmina do Vazio."),("Umbralium 🌑","The shadow ore, with its own armor and the Void Blade."),("Umbralio 🌑","El mineral de las sombras, con armadura propia y la Hoja del Vacío.")),
         F("pick", ("Também em ardósia","Cada minério aparece na pedra e na ardósia profunda, com bloco e lingote."),("Deepslate variants too","Every ore spawns in stone and deepslate, with its own block and ingot."),("También en pizarra","Cada mineral aparece en piedra y pizarra profunda, con bloque y lingote."))]),

 dict(id="someone-is-watching", name="Someone Is Watching", accent="#e11d48", art=dict(img="img/someone.png", pix=True, bg="linear-gradient(180deg,#0d0f14,#1a0a0e)"),
  t=dict(
   pt=dict(tag="Terror psicológico", h="Você não está<br><span class='gtext red'>sozinho.</span>", d="Uma silhueta entre as árvores, passos atrás de você e coisas mudando no mundo. O Observador fica mais perto a cada dia — e ele não é o único."),
   en=dict(tag="Psychological horror", h="You are not<br><span class='gtext red'>alone.</span>", d="A silhouette between the trees, footsteps behind you and things changing in the world. The Watcher gets closer every day — and he's not the only one."),
   es=dict(tag="Terror psicológico", h="No estás<br><span class='gtext red'>solo.</span>", d="Una silueta entre los árboles, pasos detrás de ti y cosas que cambian en el mundo. El Observador se acerca cada día — y no es el único.")),
  stats=[("7+", dict(pt="criaturas", en="creatures", es="criaturas")), ("∞", dict(pt="fases que pioram a cada dia", en="phases, worse every day", es="fases, peor cada día")), ("🎙️", dict(pt="usa seu microfone (opcional)", en="uses your mic (optional)", es="usa tu micrófono (opcional)"))],
  feats=[F("eye", ("O Observador","Ele aparece de longe, some quando você olha e fica mais perto a cada dia."),("The Watcher","He appears in the distance, vanishes when you look and gets closer every day."),("El Observador","Aparece a lo lejos, desaparece cuando lo miras y se acerca cada día.")),
         F("door", ("O Outro Lado","Uma Porta Estranha leva a outra dimensão onde eles não enxergam… mas ouvem."),("The Other Side","A Strange Door leads to another dimension where they can't see… but they can hear."),("El Otro Lado","Una Puerta Extraña lleva a otra dimensión donde no ven… pero oyen.")),
         F("mic", ("Seu microfone vira arma deles","N'O Outro Lado, fazer barulho no microfone te entrega. Só o volume é medido — nada é gravado."),("Your mic works against you","On the Other Side, making noise on your mic gives you away. Only the volume is measured — nothing is recorded."),("Tu micrófono te delata","En el Otro Lado, hacer ruido en el micrófono te delata. Solo se mide el volumen — nada se graba.")),
         F("skull", ("Lua de Sangue","Eventos como a Lua de Sangue trazem ondas de criaturas a cada 1 minuto e 30 segundos."),("Blood Moon","Events like the Blood Moon bring waves of creatures every 1 minute 30 seconds."),("Luna de Sangre","Eventos como la Luna de Sangre traen oleadas de criaturas cada 1 minuto y 30 segundos."))],
  extra=dict(t=dict(pt="Quem está te observando",en="Who's watching you",es="Quién te observa"), chips=dict(pt=["O Observador","O Rastejante","O Sorridente","O Pendurado","O Ouvinte","O Carrasco","Olhos","Animais falsos"],en=["The Watcher","The Crawler","The Grinner","The Hanging One","The Listener","The Executioner","Eyes","Fake animals"],es=["El Observador","El Rastrero","El Sonriente","El Colgado","El Oyente","El Verdugo","Ojos","Animales falsos"]))),

 dict(id="goods-time", name="Goods Time", sub="Shaders", accent="#fb923c", art=dict(svg=GOODS_SVG, wide=True, bg="#2a1030"),
  t=dict(
   pt=dict(tag="Shader leve e nostálgico", h="O Minecraft dos<br><span class='gtext gold'>velhos tempos.</span>", d="Um shader realista e leve com cara de lembrança boa: cores quentinhas, tom de filme antigo, pôr do sol laranja e rosa, nuvens fofinhas e noites roxas com via láctea e estrelas cadentes."),
   en=dict(tag="Light, nostalgic shader", h="Minecraft like<br><span class='gtext gold'>the good old days.</span>", d="A light, realistic shader that feels like a good memory: warm colors, an old-film tone, orange and pink sunsets, fluffy clouds and purple nights with the Milky Way and shooting stars."),
   es=dict(tag="Shader ligero y nostálgico", h="El Minecraft de<br><span class='gtext gold'>los viejos tiempos.</span>", d="Un shader realista y ligero con sabor a buen recuerdo: colores cálidos, tono de película antigua, atardeceres naranjas y rosas, nubes esponjosas y noches moradas con vía láctea y estrellas fugaces.")),
  stats=[("7", dict(pt="perfis, do Super Low ao Ultra Max", en="profiles, Super Low to Ultra Max", es="perfiles, de Super Low a Ultra Max")), ("3", dict(pt="funciona no Iris, OptiFine e Vitrail", en="works on Iris, OptiFine and Vitrail", es="funciona en Iris, OptiFine y Vitrail")), ("1.20.1 → 26.3", dict(pt="versões do Minecraft", en="Minecraft versions", es="versiones de Minecraft"))],
  feats=[F("star", ("Céu de cinema","Pôr do sol laranja e rosa, nuvens fofinhas, raios de sol e noites com via láctea e estrelas cadentes."),("Cinematic sky","Orange and pink sunsets, fluffy clouds, sun rays and nights with the Milky Way and shooting stars."),("Cielo de película","Atardeceres naranjas y rosas, nubes esponjosas, rayos de sol y noches con vía láctea y estrellas fugaces.")),
         F("leaf", ("Natureza viva","Plantas e folhas balançando com o vento, luz atravessando as folhas e névoa nos vales de manhã."),("Living nature","Plants and leaves swaying in the wind, light shining through leaves and morning mist in the valleys."),("Naturaleza viva","Plantas y hojas que se mueven con el viento, luz que atraviesa las hojas y niebla matinal en los valles.")),
         F("bolt", ("Leve de verdade","7 perfis de desempenho: do Super Low para PC fraco ao Ultra Max, com tudo no máximo."),("Truly lightweight","7 performance profiles: from Super Low for weak PCs to Ultra Max with everything maxed."),("Ligero de verdad","7 perfiles de rendimiento: desde Super Low para PCs débiles hasta Ultra Max con todo al máximo.")),
         F("eye", ("Menu Nostalgia","Ajuste o tom de filme antigo, cores vivas, tom quente, vinheta e granulado do seu jeito."),("Nostalgia menu","Tune the old-film tone, vivid colors, warmth, vignette and film grain your way."),("Menú Nostalgia","Ajusta el tono de película antigua, colores vivos, calidez, viñeta y grano a tu gusto.")),
         F("gem", ("Água bonita","Ondas na água e reflexos que, no Ultra, mostram árvores e montanhas."),("Pretty water","Water waves and reflections that show trees and mountains on Ultra."),("Agua bonita","Olas en el agua y reflejos que, en Ultra, muestran árboles y montañas.")),
         F("home", ("Tocha na mão ilumina","Segure uma tocha, lanterna ou lava e o lugar ao redor se ilumina. Nether e End têm luz própria."),("Handheld light","Hold a torch, lantern or lava and the area around you lights up. Nether and End have their own lighting."),("Antorcha en la mano","Sostén una antorcha, linterna o lava y el área a tu alrededor se ilumina. El Nether y el End tienen luz propia."))],
  extra=dict(t=dict(pt="Perfis de desempenho",en="Performance profiles",es="Perfiles de rendimiento"), chips=dict(pt=["Super Low","Low","Medium","High (padrão)","Ultra","Max","Ultra Max"],en=["Super Low","Low","Medium","High (default)","Ultra","Max","Ultra Max"],es=["Super Low","Low","Medium","High (por defecto)","Ultra","Max","Ultra Max"]))),

 dict(id="pvp-training", name="PvP Training", sub="Immortal Bot", accent="#22d3ee", art=dict(svg=PVP_SVG, bg="radial-gradient(circle at 50% 40%,#0f3a44,#081218 70%)"),
  t=dict(
   pt=dict(tag="Treino de PvP em grupo", h="Treine até<br><span class='gtext'>ficar imbatível.</span>", d="Uma arena pronta para treinar PvP com os amigos: duelos entre jogadores, bots com armadura de diamante e totens infinitos para treinar sem parar."),
   en=dict(tag="Group PvP training", h="Train until<br><span class='gtext'>you're unbeatable.</span>", d="A ready-made arena to train PvP with friends: player duels, diamond-armored bots and infinite totems so you never stop practicing."),
   es=dict(tag="Entrenamiento PvP en grupo", h="Entrena hasta<br><span class='gtext'>ser imbatible.</span>", d="Una arena lista para entrenar PvP con amigos: duelos entre jugadores, bots con armadura de diamante y tótems infinitos para entrenar sin parar.")),
  stats=[("3", dict(pt="loaders", en="loaders", es="loaders")), ("1.19 → 26.2", dict(pt="versões", en="versions", es="versiones")), ("∞", dict(pt="totens", en="totems", es="tótems"))],
  feats=[F("shield", ("Arena de treino","Um lugar pronto para lutar sem destruir o seu mundo."),("Training arena","A ready place to fight without wrecking your world."),("Arena de entrenamiento","Un lugar listo para pelear sin destruir tu mundo.")),
         F("users", ("Duelos entre jogadores","Desafie os amigos e descubra quem manda no PvP."),("Player duels","Challenge your friends and find out who rules PvP."),("Duelos entre jugadores","Desafía a tus amigos y descubre quién manda en el PvP.")),
         F("diamond", ("Bots de diamante","Oponentes com armadura de diamante para treinar mira e combo."),("Diamond bots","Diamond-armored opponents to train aim and combos."),("Bots de diamante","Oponentes con armadura de diamante para entrenar puntería y combos.")),
         F("heart", ("Totens infinitos","Treine sem perder tempo: os totens não acabam."),("Infinite totems","Train non-stop: totems never run out."),("Tótems infinitos","Entrena sin parar: los tótems no se acaban."))]),

 dict(id="bounty-hunter", name="Bounty Hunter", accent="#fbbf24", art=dict(img="img/bounty.png", pix=True, bg="radial-gradient(circle at 50% 40%,#3a2a14,#140e08 70%)"),
  t=dict(
   pt=dict(tag="Recompensas por jogadores", h="Procura-se.<br><span class='gtext gold'>Vivo ou morto.</span>", d="Coloque recompensas em diamantes pela cabeça de outros jogadores. Os caçadores recebem uma bússola que rastreia o alvo e cartazes de PROCURADO colecionáveis."),
   en=dict(tag="Player bounties", h="Wanted.<br><span class='gtext gold'>Dead or alive.</span>", d="Put diamond bounties on other players. Hunters get a compass that tracks the target and collectible WANTED posters."),
   es=dict(tag="Recompensas por jugadores", h="Se busca.<br><span class='gtext gold'>Vivo o muerto.</span>", d="Pon recompensas en diamantes por otros jugadores. Los cazadores reciben una brújula que rastrea al objetivo y carteles de SE BUSCA coleccionables.")),
  stats=[("💎", dict(pt="recompensas em diamantes", en="diamond bounties", es="recompensas en diamantes")), ("🧭", dict(pt="bússola rastreadora", en="tracking compass", es="brújula rastreadora")), ("3", dict(pt="loaders", en="loaders", es="loaders"))],
  feats=[F("diamond", ("Recompensas em diamantes","Os próprios jogadores criam as recompensas — quanto mais diamantes, mais caçadores."),("Diamond bounties","Players create the bounties themselves — more diamonds, more hunters."),("Recompensas en diamantes","Los propios jugadores crean las recompensas — más diamantes, más cazadores.")),
         F("compass", ("Bússola rastreadora","Aponta para o alvo da recompensa. Fuja se puder!"),("Tracking compass","Points to the bounty target. Run if you can!"),("Brújula rastreadora","Apunta al objetivo de la recompensa. ¡Huye si puedes!")),
         F("paper", ("Cartazes de procurado","Colecione cartazes de PROCURADO de cada alvo."),("Wanted posters","Collect WANTED posters of every target."),("Carteles de se busca","Colecciona carteles de SE BUSCA de cada objetivo.")),
         F("users", ("Feito para servidores","Perfeito para jogar com amigos em multiplayer."),("Made for servers","Perfect for multiplayer with friends."),("Hecho para servidores","Perfecto para jugar en multijugador con amigos."))]),

 dict(id="more-pickaxes", name="More Pickaxes", accent="#a78bfa", art=dict(img="img/morepickaxes.webp", contain=True, bg="radial-gradient(circle at 50% 50%,#2a1446,#0b0814 70%)"),
  t=dict(
   pt=dict(tag="9 picaretas novas", h="Minere com<br><span class='gtext'>estilo.</span>", d="Nove picaretas novas feitas de materiais que você já conhece — e de alguns que ainda não: Fragmento de Eco, Estelar e até uma Picareta Criativa."),
   en=dict(tag="9 new pickaxes", h="Mine in<br><span class='gtext'>style.</span>", d="Nine new pickaxes made from materials you already know — and a few you don't: Echo Shard, Stellar and even a Creative Pickaxe."),
   es=dict(tag="9 picos nuevos", h="Pica con<br><span class='gtext'>estilo.</span>", d="Nueve picos nuevos hechos de materiales que ya conoces — y de algunos que no: Fragmento de Eco, Estelar y hasta un Pico Creativo.")),
  stats=[("9", dict(pt="picaretas", en="pickaxes", es="picos")), ("2", dict(pt="materiais novos", en="new materials", es="materiales nuevos")), ("3", dict(pt="loaders", en="loaders", es="loaders"))],
  feats=[F("pick", ("Materiais clássicos","Ametista, Esmeralda, Obsidiana, Quartzo, Lápis-lazúli e Redstone."),("Classic materials","Amethyst, Emerald, Obsidian, Quartz, Lapis Lazuli and Redstone."),("Materiales clásicos","Amatista, Esmeralda, Obsidiana, Cuarzo, Lapislázuli y Redstone.")),
         F("star", ("Eco e Estelar","Dois materiais novos com picaretas exclusivas."),("Echo and Stellar","Two new materials with exclusive pickaxes."),("Eco y Estelar","Dos materiales nuevos con picos exclusivos.")),
         F("bolt", ("Picareta Criativa","A picareta definitiva para quem quer quebrar tudo."),("Creative Pickaxe","The ultimate pickaxe for breaking everything."),("Pico Creativo","El pico definitivo para romperlo todo.")),
         F("wrench", ("Fabric, Forge e NeoForge","Funciona do 1.19.4 até o 26.2."),("Fabric, Forge and NeoForge","Works from 1.19.4 up to 26.2."),("Fabric, Forge y NeoForge","Funciona desde la 1.19.4 hasta la 26.2."))],
  extra=dict(t=dict(pt="As 9 picaretas",en="The 9 pickaxes",es="Los 9 picos"), chips=dict(pt=["Ametista","Esmeralda","Obsidiana","Quartzo","Lápis-lazúli","Redstone","Fragmento de Eco","Estelar","Criativa"],en=["Amethyst","Emerald","Obsidian","Quartz","Lapis Lazuli","Redstone","Echo Shard","Stellar","Creative"],es=["Amatista","Esmeralda","Obsidiana","Cuarzo","Lapislázuli","Redstone","Fragmento de Eco","Estelar","Creativo"]))),

 dict(id="pode-quebrar", name="Pode Quebrar?", sub="Can I Break It?", accent="#4ade80", art=dict(img="img/podequebrar.png", pix=True, bg="radial-gradient(circle at 50% 40%,#1e2a1e,#0a0e0a 70%)"),
  t=dict(
   pt=dict(tag="Proteja suas ferramentas", h="Nunca mais quebre<br><span class='gtext'>a picareta errada.</span>", d="Antes de minerar, o mod avisa se a ferramenta coleta o bloco, recomenda a melhor e protege as ferramentas com pouca durabilidade."),
   en=dict(tag="Protect your tools", h="Never break<br><span class='gtext'>the wrong pickaxe again.</span>", d="Before you mine, the mod tells you if your tool can collect the block, recommends the best one and protects tools with low durability."),
   es=dict(tag="Protege tus herramientas", h="Nunca más rompas<br><span class='gtext'>el pico equivocado.</span>", d="Antes de picar, el mod te avisa si la herramienta recoge el bloque, recomienda la mejor y protege las herramientas con poca durabilidad.")),
  stats=[("✔", dict(pt="ferramenta certa", en="right tool", es="herramienta correcta")), ("⚠", dict(pt="aviso de durabilidade", en="durability warning", es="aviso de durabilidad")), ("🛡", dict(pt="proteção ligável", en="toggleable protection", es="protección activable"))],
  feats=[F("warn", ("Aviso de ferramenta errada","“Não coleta com esta ferramenta! Use: picareta” — antes de você perder o bloco."),("Wrong-tool warning","“Won't drop with this tool! Use: pickaxe” — before you lose the block."),("Aviso de herramienta incorrecta","“¡No se recoge con esta herramienta! Usa: pico” — antes de perder el bloque.")),
         F("check", ("Recomenda a melhor","Mostra qual ferramenta quebra o bloco mais rápido."),("Recommends the best","Shows which tool breaks the block faster."),("Recomienda la mejor","Muestra qué herramienta rompe el bloque más rápido.")),
         F("shield", ("Protege a durabilidade","Bloqueia a mineração quando a ferramenta está quase quebrando. Segure uma tecla para liberar."),("Protects durability","Blocks mining when the tool is about to break. Hold a key to override."),("Protege la durabilidad","Bloquea la minería cuando la herramienta está por romperse. Mantén una tecla para liberar.")),
         F("wrench", ("Liga e desliga","Uma tecla ativa ou desativa a proteção quando você quiser."),("Toggle on and off","One key turns the protection on or off whenever you want."),("Activa y desactiva","Una tecla activa o desactiva la protección cuando quieras."))]),

 dict(id="villagers-customized", name="Villagers Customized", accent="#4ade80", art=dict(svg=VILLAGER_SVG, bg="radial-gradient(circle at 50% 40%,#2a3a1e,#0e140a 70%)"),
  t=dict(
   pt=dict(tag="13 aldeões personalizados", h="Sua vila com<br><span class='gtext'>mais personalidade.</span>", d="Treze aldeões novos, cada um com visual próprio e ovo de spawn: do Herobrine ao Médico, do Policial ao Prisioneiro."),
   en=dict(tag="13 custom villagers", h="Give your village<br><span class='gtext'>more personality.</span>", d="Thirteen new villagers, each with its own look and spawn egg: from Herobrine to the Medic, from the Police officer to the Prisoner."),
   es=dict(tag="13 aldeanos personalizados", h="Tu aldea con<br><span class='gtext'>más personalidad.</span>", d="Trece aldeanos nuevos, cada uno con su propio estilo y huevo de spawn: desde Herobrine hasta el Médico, desde el Policía hasta el Prisionero.")),
  stats=[("13", dict(pt="aldeões", en="villagers", es="aldeanos")), ("13", dict(pt="ovos de spawn", en="spawn eggs", es="huevos de spawn")), ("4", dict(pt="plataformas, com Bedrock", en="platforms, incl. Bedrock", es="plataformas, con Bedrock"))],
  feats=[F("users", ("13 visuais novos","Cada aldeão tem textura e personalidade próprias."),("13 new looks","Each villager has its own texture and personality."),("13 estilos nuevos","Cada aldeano tiene su propia textura y personalidad.")),
         F("egg", ("Ovos de spawn","Coloque qualquer aldeão onde quiser no criativo."),("Spawn eggs","Place any villager wherever you want in creative."),("Huevos de spawn","Coloca cualquier aldeano donde quieras en creativo.")),
         F("home", ("Vilas mais vivas","Misture com os aldeões normais e deixe a vila mais divertida."),("Livelier villages","Mix them with regular villagers for a more fun village."),("Aldeas más vivas","Mézclalos con los aldeanos normales y haz la aldea más divertida.")),
         F("wrench", ("Java e Bedrock","Fabric, Forge e NeoForge do 1.19.4 ao 26.2 — e addon para Bedrock 1.26.10+."),("Java and Bedrock","Fabric, Forge and NeoForge from 1.19.4 to 26.2 — plus a Bedrock 1.26.10+ add-on."),("Java y Bedrock","Fabric, Forge y NeoForge de la 1.19.4 a la 26.2 — y addon para Bedrock 1.26.10+."))],
  extra=dict(t=dict(pt="Alguns dos aldeões",en="Some of the villagers",es="Algunos de los aldeanos"), chips=dict(pt=["Herobrine","Médico","Policial","Construtor","Esqueleto","Prisioneiro","Chorão","Royale","Steve","Descolado"],en=["Herobrine","Medic","Police","Builder","Skeleton","Prisoner","Crying","Royale","Steve","Cool"],es=["Herobrine","Médico","Policía","Constructor","Esqueleto","Prisionero","Llorón","Royale","Steve","Genial"]))),

 dict(id="capivaracraft", name="CapivaraCraft", accent="#4ade80", art=dict(img="img/capivaracraft.png", pix=True, bg="radial-gradient(circle at 50% 40%,#1e3a2e,#0a140e 70%)"),
  t=dict(
   pt=dict(tag="O mod da capivara", h="Todo mundo merece<br><span class='gtext'>uma capivara.</span>", d="Capivaras no Minecraft, com minério, ferramentas e armadura de capivara — e o lendário tapete de capivara."),
   en=dict(tag="The capybara mod", h="Everyone deserves<br><span class='gtext'>a capybara.</span>", d="Capybaras in Minecraft, with capybara ore, tools and armor — and the legendary capybara carpet."),
   es=dict(tag="El mod del carpincho", h="Todos merecen<br><span class='gtext'>un carpincho.</span>", d="Carpinchos en Minecraft, con mineral, herramientas y armadura de carpincho — y la legendaria alfombra de carpincho.")),
  stats=[("🦫", dict(pt="capivaras", en="capybaras", es="carpinchos")), ("15+", dict(pt="itens e blocos", en="items and blocks", es="objetos y bloques")), ("3", dict(pt="versões do Minecraft", en="Minecraft versions", es="versiones de Minecraft"))],
  feats=[F("leaf", ("Capivaras de verdade","Elas aparecem no mundo e têm ovo de spawn próprio."),("Real capybaras","They spawn in the world and have their own spawn egg."),("Carpinchos de verdad","Aparecen en el mundo y tienen su propio huevo de spawn.")),
         F("pick", ("Minério de capivara","Encontre o minério (também em ardósia) e faça pepitas, lingotes e blocos."),("Capybara ore","Find the ore (also in deepslate) and craft nuggets, ingots and blocks."),("Mineral de carpincho","Encuentra el mineral (también en pizarra) y fabrica pepitas, lingotes y bloques.")),
         F("shield", ("Equipamento completo","Espada, picareta, machado, pá, enxada e armadura completa."),("Full gear","Sword, pickaxe, axe, shovel, hoe and a full armor set."),("Equipo completo","Espada, pico, hacha, pala, azada y armadura completa.")),
         F("star", ("O tapete lendário","O item mais importante do Minecraft: o tapete de capivara."),("The legendary carpet","The most important item in Minecraft: the capybara carpet."),("La alfombra legendaria","El objeto más importante de Minecraft: la alfombra de carpincho."))]),
]

UI = {
 "pt": dict(back="Luisin4343", overview="Resumo", features="Recursos", download="Download", install="Instalação", dl="Baixar", dlFree="Baixar grátis", how="Como instalar", featTitle="O que tem no mod", dlTitle="Escolha sua versão", dlSub="Pegue o arquivo do seu loader e da sua versão do Minecraft.", modVer="Versão do mod", mcVer="Minecraft", loader="Loader", size="Tamanho", latest="Mais recente", installTitle="Como instalar", other="Outros mods", seeAll="Ver todos os mods", disclaimer="Mod feito por fã. Não é um produto oficial do Minecraft nem associado à Mojang ou Microsoft.", beta="Beta", files="arquivos", likeIt="Curtiu? Deixa um comentário na página do Luisin4343!", comment="Comentar",
   steps=dict(shader=["Instale o <b>Iris</b> (Fabric/NeoForge) ou o <b>OptiFine</b> para a sua versão do Minecraft.","Baixe o arquivo <b>.zip</b> do shader e <b>não descompacte</b>.","Coloque o .zip na pasta <code>shaderpacks</code> (<code>%appdata%\\.minecraft\\shaderpacks</code>).","No jogo: Opções → Vídeo → Shaders e escolha o Goods Time. Ajuste o perfil se precisar!"], bedrock=["Baixe o arquivo <b>.mcaddon</b> (Minecraft Bedrock 1.26.10 ou mais novo).","Abra o arquivo: o Minecraft importa os pacotes sozinho. No celular, use “Abrir com Minecraft”.","Crie ou edite um mundo e ative o pacote de <b>comportamento</b> e o de <b>recursos</b>.","Entre no mundo e use os ovos de spawn no criativo!"], fabric=["Instale o <b>Fabric Loader</b> para a sua versão do Minecraft.","Baixe também o <b>Fabric API</b> da mesma versão.","Coloque os dois arquivos na pasta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","Abra o jogo com o perfil Fabric e divirta-se!"], forge=["Instale o <b>Forge</b> para a sua versão do Minecraft.","Baixe o arquivo do mod para Forge.","Coloque na pasta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","Abra o jogo com o perfil Forge e divirta-se!"], neoforge=["Instale o <b>NeoForge</b> para a sua versão do Minecraft.","Baixe o arquivo do mod para NeoForge.","Coloque na pasta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","Abra o jogo com o perfil NeoForge e divirta-se!"])),
 "en": dict(back="Luisin4343", overview="Overview", features="Features", download="Download", install="Install", dl="Download", dlFree="Free download", how="How to install", featTitle="What's in the mod", dlTitle="Choose your version", dlSub="Grab the file for your loader and Minecraft version.", modVer="Mod version", mcVer="Minecraft", loader="Loader", size="Size", latest="Latest", installTitle="How to install", other="Other mods", seeAll="See all mods", disclaimer="Fan-made mod. Not an official Minecraft product and not associated with Mojang or Microsoft.", beta="Beta", files="files", likeIt="Enjoyed it? Leave a comment on Luisin4343's page!", comment="Comment",
   steps=dict(shader=["Install <b>Iris</b> (Fabric/NeoForge) or <b>OptiFine</b> for your Minecraft version.","Download the shader <b>.zip</b> and <b>don't unzip it</b>.","Put the .zip in the <code>shaderpacks</code> folder (<code>%appdata%\\.minecraft\\shaderpacks</code>).","In game: Options → Video → Shaders and pick Goods Time. Change the profile if needed!"], bedrock=["Download the <b>.mcaddon</b> file (Minecraft Bedrock 1.26.10 or newer).","Open the file: Minecraft imports the packs automatically. On mobile, use “Open with Minecraft”.","Create or edit a world and turn on the <b>behavior</b> and <b>resource</b> packs.","Join the world and use the spawn eggs in creative!"], fabric=["Install <b>Fabric Loader</b> for your Minecraft version.","Also download <b>Fabric API</b> for the same version.","Put both files in the <code>mods</code> folder (<code>%appdata%\\.minecraft\\mods</code>).","Launch the game with the Fabric profile and have fun!"], forge=["Install <b>Forge</b> for your Minecraft version.","Download the Forge file of the mod.","Put it in the <code>mods</code> folder (<code>%appdata%\\.minecraft\\mods</code>).","Launch the game with the Forge profile and have fun!"], neoforge=["Install <b>NeoForge</b> for your Minecraft version.","Download the NeoForge file of the mod.","Put it in the <code>mods</code> folder (<code>%appdata%\\.minecraft\\mods</code>).","Launch the game with the NeoForge profile and have fun!"])),
 "es": dict(back="Luisin4343", overview="Resumen", features="Características", download="Descarga", install="Instalación", dl="Descargar", dlFree="Descargar gratis", how="Cómo instalar", featTitle="Qué trae el mod", dlTitle="Elige tu versión", dlSub="Descarga el archivo de tu loader y tu versión de Minecraft.", modVer="Versión del mod", mcVer="Minecraft", loader="Loader", size="Tamaño", latest="Más reciente", installTitle="Cómo instalar", other="Otros mods", seeAll="Ver todos los mods", disclaimer="Mod hecho por un fan. No es un producto oficial de Minecraft ni está asociado con Mojang o Microsoft.", beta="Beta", files="archivos", likeIt="¿Te gustó? ¡Deja un comentario en la página de Luisin4343!", comment="Comentar",
   steps=dict(shader=["Instala <b>Iris</b> (Fabric/NeoForge) u <b>OptiFine</b> para tu versión de Minecraft.","Descarga el <b>.zip</b> del shader y <b>no lo descomprimas</b>.","Pon el .zip en la carpeta <code>shaderpacks</code> (<code>%appdata%\\.minecraft\\shaderpacks</code>).","En el juego: Opciones → Video → Shaders y elige Goods Time. ¡Cambia el perfil si lo necesitas!"], bedrock=["Descarga el archivo <b>.mcaddon</b> (Minecraft Bedrock 1.26.10 o más nuevo).","Abre el archivo: Minecraft importa los paquetes solo. En el móvil, usa “Abrir con Minecraft”.","Crea o edita un mundo y activa el paquete de <b>comportamiento</b> y el de <b>recursos</b>.","¡Entra al mundo y usa los huevos de spawn en creativo!"], fabric=["Instala <b>Fabric Loader</b> para tu versión de Minecraft.","Descarga también <b>Fabric API</b> de la misma versión.","Pon los dos archivos en la carpeta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","¡Abre el juego con el perfil Fabric y diviértete!"], forge=["Instala <b>Forge</b> para tu versión de Minecraft.","Descarga el archivo del mod para Forge.","Ponlo en la carpeta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","¡Abre el juego con el perfil Forge y diviértete!"], neoforge=["Instala <b>NeoForge</b> para tu versión de Minecraft.","Descarga el archivo del mod para NeoForge.","Ponlo en la carpeta <code>mods</code> (<code>%appdata%\\.minecraft\\mods</code>).","¡Abre el juego con el perfil NeoForge y diviértete!"])),
}
LN = {"fabric": "Fabric", "forge": "Forge", "neoforge": "NeoForge", "bedrock": "Bedrock", "shader": "Iris / OptiFine"}

def vkey(v): return [int(x) for x in v.split(".")]
def kb(n): return f"{n/1048576:.1f} MB" if n > 1048576 else f"{round(n/1024)} KB"
e = html.escape

CSS = open(os.path.join(ROOT, "page.css"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "page.css")) else ""

def build(p):
    files = [f for f in FILES if f["p"] == p["id"]]
    loaders = [l for l in ["fabric", "forge", "neoforge", "bedrock", "shader"] if any(f["loader"] == l for f in files)]
    mcs = sorted({v for f in files if f["loader"] != "bedrock" for v in (f["mc"], f.get("mcto") or f["mc"])}, key=vkey) or sorted({f["mc"] for f in files}, key=vkey)
    ver = files[0]["tag"].split("-v", 1)[1]
    a = p["art"]
    if "svg" in a and a.get("wide"):
        art = f'<div class="art cover wide">{a["svg"]}</div>'
    elif "svg" in a:
        art = f'<div class="art" style="background:{a["bg"]}"><div class="pixsvg">{a["svg"]}</div></div>'
    elif a.get("cover"):
        art = f'<div class="art cover"><img src="../../{a["img"]}" alt=""></div>'
    else:
        cls = "pix" if a.get("pix") else "contain"
        art = f'<div class="art" style="background:{a.get("bg","#0a0e18")}"><img class="{cls}" src="../../{a["img"]}" alt=""></div>'
    thumb = (f'<img src="../../{a["img"]}" alt="">' if "img" in a else f'<span class="tsvg" style="background:{a["bg"]}">{a["svg"]}</span>')

    def T(key):  # elemento traduzível simples
        return {l: UI[l][key] for l in UI}
    dict_ = {}
    def tr(k, vals):
        dict_[k] = vals
        return f'data-t="{k}"'

    feats_html = "".join(
        f'<div class="feat"><span class="fi">{icon(f["i"])}</span><h3 {tr(f"f{i}t", {l: f[l][0] for l in ("pt","en","es")})}>{e(f["pt"][0])}</h3><p {tr(f"f{i}d", {l: f[l][1] for l in ("pt","en","es")})}>{e(f["pt"][1])}</p></div>'
        for i, f in enumerate(p["feats"]))
    stats_html = "".join(f'<div class="stat"><strong>{e(v)}</strong><span {tr(f"s{i}", lbl)}>{e(lbl["pt"])}</span></div>' for i, (v, lbl) in enumerate(p["stats"]))
    extra_html = ""
    if p.get("extra"):
        x = p["extra"]
        dict_["xchips"] = {l: x["chips"][l] for l in x["chips"]}
        extra_html = f'<div class="extra"><h3 {tr("xt", x["t"])}>{e(x["t"]["pt"])}</h3><div class="chips" id="xchips">' + "".join(f'<span class="xchip"><i>{n+1:02d}</i>{e(c)}</span>' for n, c in enumerate(x["chips"]["pt"])) + "</div></div>"

    # downloads
    tabs = "".join(f'<button class="ltab{" on" if i==0 else ""}" data-l="{l}"><i class="ld {l}"></i>{LN[l]} <small>{sum(1 for f in files if f["loader"]==l)}</small></button>' for i, l in enumerate(loaders))
    panels = ""
    for i, l in enumerate(loaders):
        rows = sorted([f for f in files if f["loader"] == l], key=lambda f: vkey(f["mc"]), reverse=True)
        cards = ""
        for j, f in enumerate(rows):
            cards += (f'<div class="dcard{" top" if j==0 else ""}">' +
                      (f'<div class="dtop"><div><small>Minecraft Java</small><strong style="font-size:26px">{e(f["mc"])} → {e(f["mcto"])}</strong></div>' if f.get("mcto") else f'<div class="dtop"><div><small>Minecraft Bedrock</small><strong>{e(f["mc"])}+</strong></div>' if f["loader"] == "bedrock" else f'<div class="dtop"><div><small {tr("mcVer", T("mcVer"))}>Minecraft</small><strong>{e(f["mc"])}</strong></div>') + (f'<span class="badge" {tr("latest", T("latest"))}>{e(UI["pt"]["latest"])}</span>' if j == 0 else "") + '</div>'
                      f'<div class="dfile">{icon("paper")}<span>{e(f["file"])}</span></div>'
                      f'<div class="dmeta"><span><span data-t="modVer">{e(UI["pt"]["modVer"])}</span> <b>{e(f["ver"])}</b></span><span>{kb(f["size"])}</span></div>'
                      f'<a class="btn {"btn-primary" if j==0 else "btn-ghost"}" href="{REL}{f["tag"]}/{f["file"]}">{icon("dl",2.4)}<span data-t="dl">{e(UI["pt"]["dl"])}</span> · {"Shader" if f.get("mcto") else ("Bedrock" if f["loader"] == "bedrock" else "MC") + " " + e(f["mc"]) + ("+" if f["loader"] == "bedrock" else "")}</a></div>')
        panels += f'<div class="lpanel{" on" if i==0 else ""}" data-l="{l}"><div class="dgrid">{cards}</div></div>'
    dict_["dl"] = T("dl"); dict_["modVer"] = T("modVer")

    steps_html = ""
    for i, l in enumerate(loaders):
        dict_[f"st_{l}"] = {lg: UI[lg]["steps"][l] for lg in UI}
        steps_html += f'<div class="ipanel{" on" if i==0 else ""}" data-l="{l}"><ol class="steps" id="st_{l}">' + "".join(f'<li><span class="n">{n+1:02d}</span><p>{s}</p></li>' for n, s in enumerate(UI["pt"]["steps"][l])) + "</ol></div>"

    idx = PROJECTS.index(p)
    others = [PROJECTS[(idx + k) % len(PROJECTS)] for k in range(1, len(PROJECTS))]
    other_html = "".join(
        f'<a class="ocard" href="../{o["id"]}/">' + (f'<img src="../../{o["art"]["img"]}" alt="" class="{"pix" if o["art"].get("pix") else ""}">' if "img" in o["art"] else f'<span class="tsvg" style="background:{o["art"]["bg"]}">{o["art"]["svg"]}</span>') + f'<span><b>{e(o["name"])}</b><small data-t="o_{o["id"]}">{e(o["t"]["pt"]["tag"])}</small></span></a>'
        for o in others[:4])
    for o in others[:4]:
        dict_[f"o_{o['id']}"] = {l: o["t"][l]["tag"] for l in o["t"]}

    for k in ["overview","features","download","install","dl","dlFree","how","featTitle","dlTitle","dlSub","installTitle","other","seeAll","disclaimer","likeIt","comment"]:
        dict_[k] = T(k)
    dict_["tag"] = {l: p["t"][l]["tag"] for l in p["t"]}
    dict_["h"] = {l: p["t"][l]["h"] for l in p["t"]}
    dict_["lead"] = {l: p["t"][l]["d"] for l in p["t"]}
    html_dict = ["h"]

    page = TEMPLATE
    rep = {
     "{{NAME}}": e(p["name"]), "{{SUB}}": e(p.get("sub", "")), "{{ID}}": p["id"], "{{ACCENT}}": p["accent"], "{{VER}}": e(ver),
     "{{TAG}}": e(p["t"]["pt"]["tag"]), "{{H}}": p["t"]["pt"]["h"], "{{LEAD}}": e(p["t"]["pt"]["d"]),
     "{{LOADER_CHIPS}}": "".join(f'<span class="lchip {l}">{LN[l]}</span>' for l in loaders),
     "{{LOADERS_TXT}}": " · ".join(LN[l] for l in loaders), "{{MCRANGE}}": e(mcs[0] + (" → " + mcs[-1] if len(mcs) > 1 else "")), "{{NFILES}}": str(len(files)),
     "{{ART}}": art, "{{THUMB}}": thumb, "{{STATS}}": stats_html, "{{FEATS}}": feats_html, "{{EXTRA}}": extra_html,
     "{{TABS}}": tabs, "{{PANELS}}": panels, "{{ITABS}}": tabs.replace("ltab", "itab"), "{{STEPS}}": steps_html, "{{OTHERS}}": other_html,
     "{{BETA}}": f'<span class="badge beta" data-t="beta">Beta</span>' if p.get("beta") else "",
     "{{DICT}}": json.dumps(dict_, ensure_ascii=False), "{{HTMLKEYS}}": json.dumps(html_dict), "{{CSS}}": CSS,
     "{{DESC}}": e(p["t"]["pt"]["d"]),
    }
    dict_["beta"] = T("beta")
    rep["{{DICT}}"] = json.dumps(dict_, ensure_ascii=False)
    for k, v in rep.items():
        page = page.replace(k, v)
    os.makedirs(os.path.join(ROOT, "p", p["id"]), exist_ok=True)
    open(os.path.join(ROOT, "p", p["id"], "index.html"), "w", encoding="utf-8").write(page)
    return len(files)

TEMPLATE = open(os.path.join(ROOT, "page.tpl.html"), encoding="utf-8").read()
if __name__ == "__main__":
    for p in PROJECTS:
        print(p["id"], build(p), "arquivos")
