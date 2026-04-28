"""Populate Casa Gohan SQLite DB with curated dataset.

Run with:  python seed.py
"""
import json
import os
from flask import Flask
from models import db, Recipe, Ingredient, Shop, RecipeIngredient


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "casa_gohan.db")


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    return app


# ---------------------------------------------------------------------------
# INGREDIENTS (32) — categorie: alga, salsa, riso/cereale, pesce, verdura,
#                              condimento, proteina, pasta, dolce
# ---------------------------------------------------------------------------
INGREDIENTS = [
    # alghe
    {"nome": "Kombu", "nome_jp": "昆布", "categoria": "alga",
     "descrizione": "Alga essiccata fondamentale per il dashi. Ricca di umami e glutammati naturali.",
     "immagine_url": "https://images.unsplash.com/photo-1611080541599-8c6dbde6ed28?w=600&q=80",
     "dove_comprarlo": "Kathay, Kazoku, Tokyo Express Market"},
    {"nome": "Wakame", "nome_jp": "若布", "categoria": "alga",
     "descrizione": "Alga delicata che si reidrata in pochi minuti, base della miso shiru.",
     "immagine_url": "https://images.unsplash.com/photo-1607301406259-dfb186e15de8?w=600&q=80",
     "dove_comprarlo": "Kathay, Asia Market"},
    {"nome": "Nori", "nome_jp": "海苔", "categoria": "alga",
     "descrizione": "Foglio di alga tostata, indispensabile per onigiri e maki.",
     "immagine_url": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi giapponesi"},

    # salse e fermentati
    {"nome": "Salsa di soia (shoyu)", "nome_jp": "醤油", "categoria": "salsa",
     "descrizione": "Salsa fermentata di soia e grano, equilibrata e salata. Cuore della cucina giapponese.",
     "immagine_url": "https://images.unsplash.com/photo-1589476993333-f55b84301219?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Mirin", "nome_jp": "みりん", "categoria": "salsa",
     "descrizione": "Vino di riso dolce per cucinare; aggiunge brillantezza e dolcezza ai piatti.",
     "immagine_url": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=600&q=80",
     "dove_comprarlo": "Kathay, Nishiki Market"},
    {"nome": "Sake da cucina", "nome_jp": "料理酒", "categoria": "salsa",
     "descrizione": "Sake di qualità da cucina, smorza l'odore del pesce e profuma le marinature.",
     "immagine_url": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=600&q=80",
     "dove_comprarlo": "Kathay, Tokyo Express"},
    {"nome": "Miso bianco", "nome_jp": "白味噌", "categoria": "salsa",
     "descrizione": "Pasta fermentata di soia chiara, dolce e delicata. Ideale per zuppe leggere.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Kathay, Kazoku"},
    {"nome": "Miso rosso", "nome_jp": "赤味噌", "categoria": "salsa",
     "descrizione": "Miso fermentato a lungo, intenso e salato, tipico del Kansai.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Nishiki Market Italia"},
    {"nome": "Ponzu", "nome_jp": "ポン酢", "categoria": "salsa",
     "descrizione": "Salsa agrumata a base di shoyu e yuzu, perfetta come condimento per pesce.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Kathay"},

    # riso e cereali
    {"nome": "Riso shari (japonica)", "nome_jp": "舎利", "categoria": "riso",
     "descrizione": "Riso a chicco corto, ricco di amido. La base di sushi, onigiri e donburi.",
     "immagine_url": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Panko", "nome_jp": "パン粉", "categoria": "riso",
     "descrizione": "Pangrattato giapponese a fiocchi, dona croccantezza alle fritture.",
     "immagine_url": "https://images.unsplash.com/photo-1607301406259-dfb186e15de8?w=600&q=80",
     "dove_comprarlo": "Kathay, Asia Market"},
    {"nome": "Farina per tempura", "nome_jp": "天ぷら粉", "categoria": "riso",
     "descrizione": "Mix di farine già bilanciato per ottenere una pastella leggera e croccante.",
     "immagine_url": "https://images.unsplash.com/photo-1604329760661-e71dc83f8f26?w=600&q=80",
     "dove_comprarlo": "Tokyo Express, Kathay"},

    # pasta
    {"nome": "Ramen noodles", "nome_jp": "ラーメン", "categoria": "pasta",
     "descrizione": "Tagliatelle di grano con kansui, dalla tipica consistenza elastica.",
     "immagine_url": "https://images.unsplash.com/photo-1626804475297-41608ea09aeb?w=600&q=80",
     "dove_comprarlo": "Kathay, Tokyo Express"},
    {"nome": "Soba", "nome_jp": "蕎麦", "categoria": "pasta",
     "descrizione": "Tagliatelle di grano saraceno, servite calde o fredde con tsuyu.",
     "immagine_url": "https://images.unsplash.com/photo-1626804475297-41608ea09aeb?w=600&q=80",
     "dove_comprarlo": "Kathay, Nishiki Market"},
    {"nome": "Udon", "nome_jp": "うどん", "categoria": "pasta",
     "descrizione": "Spessi noodle di grano dalla consistenza morbida ed elastica.",
     "immagine_url": "https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Gyoza wrappers", "nome_jp": "餃子の皮", "categoria": "pasta",
     "descrizione": "Sfoglie sottili di grano per ravioli ripieni, vendute fresche o congelate.",
     "immagine_url": "https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=600&q=80",
     "dove_comprarlo": "Asia Market, Kazoku"},

    # pesce / proteine
    {"nome": "Katsuobushi", "nome_jp": "鰹節", "categoria": "pesce",
     "descrizione": "Fiocchi di tonnetto essiccato, affumicato e fermentato. Base del dashi.",
     "immagine_url": "https://images.unsplash.com/photo-1611080541599-8c6dbde6ed28?w=600&q=80",
     "dove_comprarlo": "Kathay, Nishiki Market"},
    {"nome": "Narutomaki", "nome_jp": "鳴門巻き", "categoria": "pesce",
     "descrizione": "Pasta di pesce a spirale rosa, decorazione classica del ramen.",
     "immagine_url": "https://images.unsplash.com/photo-1591814468924-caf88d1232e1?w=600&q=80",
     "dove_comprarlo": "Tokyo Express"},
    {"nome": "Tofu", "nome_jp": "豆腐", "categoria": "proteina",
     "descrizione": "Cagliata di soia, disponibile silken (kinugoshi) o sodo (momen).",
     "immagine_url": "https://images.unsplash.com/photo-1535930891776-0c2dfb7fda1a?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Edamame", "nome_jp": "枝豆", "categoria": "proteina",
     "descrizione": "Baccelli di soia immaturi, lessati e salati. Snack tipico da izakaya.",
     "immagine_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&q=80",
     "dove_comprarlo": "Kathay, surgelati"},
    {"nome": "Uovo", "nome_jp": "卵", "categoria": "proteina",
     "descrizione": "Centrale in tamagoyaki, katsudon, ramen ajitama. Sceglilo molto fresco.",
     "immagine_url": "https://images.unsplash.com/photo-1587486913049-53fc88980cfc?w=600&q=80",
     "dove_comprarlo": "Supermercato"},
    {"nome": "Maiale (lombo)", "nome_jp": "豚肉", "categoria": "proteina",
     "descrizione": "Lombo o costine, base di tonkatsu, chashu, gyoza.",
     "immagine_url": "https://images.unsplash.com/photo-1432139509613-5c4255815697?w=600&q=80",
     "dove_comprarlo": "Macelleria"},
    {"nome": "Pollo", "nome_jp": "鶏肉", "categoria": "proteina",
     "descrizione": "Cosce con la pelle per yakitori, petto per oyakodon.",
     "immagine_url": "https://images.unsplash.com/photo-1587593810167-a84920ea0781?w=600&q=80",
     "dove_comprarlo": "Macelleria"},
    {"nome": "Gamberi", "nome_jp": "海老", "categoria": "pesce",
     "descrizione": "Per tempura sceglili medio-grandi, freschi o decongelati con cura.",
     "immagine_url": "https://images.unsplash.com/photo-1585518419759-7fe2e0fbf8a6?w=600&q=80",
     "dove_comprarlo": "Pescheria"},

    # verdure
    {"nome": "Cipollotto", "nome_jp": "葱", "categoria": "verdura",
     "descrizione": "Negi giapponese: nella nostra versione il cipollotto verde è perfetto.",
     "immagine_url": "https://images.unsplash.com/photo-1610348725531-843dff563e2c?w=600&q=80",
     "dove_comprarlo": "Mercato"},
    {"nome": "Daikon", "nome_jp": "大根", "categoria": "verdura",
     "descrizione": "Ravanello bianco lungo, dolce e croccante. Si grattugia o si stufa.",
     "immagine_url": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=600&q=80",
     "dove_comprarlo": "Asia Market"},
    {"nome": "Cavolo cappuccio", "nome_jp": "キャベツ", "categoria": "verdura",
     "descrizione": "Tagliato finissimo è la base dell'okonomiyaki e il contorno di tonkatsu.",
     "immagine_url": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=600&q=80",
     "dove_comprarlo": "Mercato"},
    {"nome": "Shiitake", "nome_jp": "椎茸", "categoria": "verdura",
     "descrizione": "Funghi profumati, freschi o secchi (questi ultimi sono più intensi).",
     "immagine_url": "https://images.unsplash.com/photo-1564489563601-c53cfc451e93?w=600&q=80",
     "dove_comprarlo": "Kathay, Asia Market"},
    {"nome": "Zenzero", "nome_jp": "生姜", "categoria": "verdura",
     "descrizione": "Fresco grattugiato profuma marinature; sottaceto (gari) accompagna il sushi.",
     "immagine_url": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&q=80",
     "dove_comprarlo": "Mercato"},

    # condimenti / spezie
    {"nome": "Sesamo bianco", "nome_jp": "白胡麻", "categoria": "condimento",
     "descrizione": "Tostato esalta il profumo. Si usa intero o macinato (suri-goma).",
     "immagine_url": "https://images.unsplash.com/photo-1604329760661-e71dc83f8f26?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Togarashi (shichimi)", "nome_jp": "七味唐辛子", "categoria": "condimento",
     "descrizione": "Mix di sette spezie tra cui peperoncino, scorza di yuzu e sansho.",
     "immagine_url": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&q=80",
     "dove_comprarlo": "Kathay, Nishiki Market"},
    {"nome": "Wasabi", "nome_jp": "山葵", "categoria": "condimento",
     "descrizione": "Ravanello giapponese piccante. Quello vero è raro, in pasta è più diffuso.",
     "immagine_url": "https://images.unsplash.com/photo-1580822184713-fc5400e7fe10?w=600&q=80",
     "dove_comprarlo": "Kathay"},
    {"nome": "Furikake", "nome_jp": "ふりかけ", "categoria": "condimento",
     "descrizione": "Mix secco da spolverare sul riso: alga, sesamo, pesce, sale.",
     "immagine_url": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600&q=80",
     "dove_comprarlo": "Kathay, Tokyo Express"},
    {"nome": "Aceto di riso", "nome_jp": "米酢", "categoria": "condimento",
     "descrizione": "Aceto delicato per il riso del sushi e per ponzu fatti in casa.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Tutti i negozi"},
    {"nome": "Olio di sesamo", "nome_jp": "胡麻油", "categoria": "condimento",
     "descrizione": "Olio tostato dal profumo intenso, usato a fine cottura o nelle marinature.",
     "immagine_url": "https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=600&q=80",
     "dove_comprarlo": "Asia Market, Kathay"},

    # dolci
    {"nome": "Farina di riso glutinoso (mochiko)", "nome_jp": "餅粉", "categoria": "dolce",
     "descrizione": "Farina ricavata da riso glutinoso, base per mochi e dango.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Kathay, Nishiki Market"},
    {"nome": "Anko (pasta di azuki)", "nome_jp": "餡子", "categoria": "dolce",
     "descrizione": "Pasta dolce di fagioli rossi azuki, ripieno classico di mochi e dorayaki.",
     "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=600&q=80",
     "dove_comprarlo": "Nishiki Market"},
    {"nome": "Zucchero", "nome_jp": "砂糖", "categoria": "condimento",
     "descrizione": "Bilancia il salato di shoyu e miso nei piatti agrodolci.",
     "immagine_url": "https://images.unsplash.com/photo-1587486913049-53fc88980cfc?w=600&q=80",
     "dove_comprarlo": "Supermercato"},
    {"nome": "Sale", "nome_jp": "塩", "categoria": "condimento",
     "descrizione": "Sale fino o fiocchi (ad esempio di Okinawa) per condire delicatamente.",
     "immagine_url": "https://images.unsplash.com/photo-1587486913049-53fc88980cfc?w=600&q=80",
     "dove_comprarlo": "Supermercato"},
    {"nome": "Brodo dashi", "nome_jp": "出汁", "categoria": "salsa",
     "descrizione": "Brodo base giapponese di kombu e katsuobushi: l'umami in forma liquida.",
     "immagine_url": "https://images.unsplash.com/photo-1611080541599-8c6dbde6ed28?w=600&q=80",
     "dove_comprarlo": "Si prepara o si compra in granuli (hondashi)"},
]


# ---------------------------------------------------------------------------
# RECIPES (12)
# ---------------------------------------------------------------------------
RECIPES = [
    {
        "nome_jp": "醤油ラーメン (Shoyu Ramen)",
        "nome_it": "Ramen alla salsa di soia",
        "regione": "Tokyo",
        "categoria": "noodles",
        "difficolta": 3,
        "tempo_minuti": 120,
        "porzioni": 2,
        "nota_storica": (
            "Il ramen arriva in Giappone all'inizio del Novecento dai venditori cinesi "
            "del porto di Yokohama, dove veniva chiamato shina-soba. "
            "La versione shoyu, sviluppata a Tokyo, mescola un brodo limpido di pollo "
            "con un tare alla salsa di soia. Diventa cibo popolare nel dopoguerra, "
            "quando la farina americana arriva in massa, e oggi è uno dei comfort food più amati."
        ),
        "procedimento": [
            "Prepara un brodo leggero con pollo, cipollotti, zenzero e kombu per 2 ore a fuoco basso.",
            "Filtralo e mantienilo caldo. Prepara il tare mescolando shoyu, mirin e un cucchiaio di sake.",
            "Cuoci il maiale a fuoco lento in shoyu, sake e zucchero per ottenere il chashu, poi affettalo sottile.",
            "Cuoci le uova ramen 6 minuti, raffreddale e marinale 30 min in shoyu e mirin.",
            "Lessa i ramen noodles secondo confezione, scola e dividi nelle ciotole.",
            "Versa 2 cucchiai di tare, copri con il brodo bollente, completa con chashu, uovo, narutomaki, cipollotto, nori."
        ],
        "youtube_url": "https://www.youtube.com/embed/9WByCi5VnbY",
        "immagine_url": "https://images.unsplash.com/photo-1623341214825-9f4f963727da?w=1200&q=80",
        "ingredienti": [
            ("Ramen noodles", "200g", False),
            ("Salsa di soia (shoyu)", "60ml", False),
            ("Mirin", "30ml", False),
            ("Sake da cucina", "20ml", False),
            ("Maiale (lombo)", "200g", False),
            ("Uovo", "2", False),
            ("Cipollotto", "1", False),
            ("Nori", "2 fogli", True),
            ("Narutomaki", "4 fette", True),
            ("Kombu", "10g", False),
            ("Pollo", "300g", False),
        ],
    },
    {
        "nome_jp": "おにぎり (Onigiri)",
        "nome_it": "Polpette di riso",
        "regione": "Tutto il Giappone",
        "categoria": "riso",
        "difficolta": 1,
        "tempo_minuti": 20,
        "porzioni": 4,
        "nota_storica": (
            "Le onigiri compaiono nelle cronache fin dal periodo Heian, "
            "quando i samurai le portavano in battaglia come pasto pratico. "
            "Originariamente erano riso ovale insaporito con sale, oggi sono il "
            "cuore del bento e dei konbini moderni: economiche, complete, fatte per essere mangiate con le mani."
        ),
        "procedimento": [
            "Cuoci 300g di riso shari e lascialo intiepidire 5 minuti coperto.",
            "Bagnati le mani con acqua salata: il sale aiuta la conservazione e dà sapore.",
            "Forma triangoli da 100g racchiudendo al centro un cuore di umeboshi, salmone o tonno e maionese.",
            "Avvolgi una striscia di nori sulla base, servi subito o entro 6 ore."
        ],
        "youtube_url": "https://www.youtube.com/embed/uxj206BOHSM",
        "immagine_url": "https://images.unsplash.com/photo-1564834724105-918b73d1b9e0?w=1200&q=80",
        "ingredienti": [
            ("Riso shari (japonica)", "300g", False),
            ("Nori", "2 fogli", False),
            ("Sale", "5g", False),
            ("Furikake", "20g", True),
        ],
    },
    {
        "nome_jp": "味噌汁 (Miso Shiru)",
        "nome_it": "Zuppa di miso",
        "regione": "Tutto il Giappone",
        "categoria": "zuppe",
        "difficolta": 1,
        "tempo_minuti": 15,
        "porzioni": 2,
        "nota_storica": (
            "La miso shiru è la colazione tradizionale giapponese, accompagnata da riso e tsukemono. "
            "Il miso, fermentato per mesi, è documentato fin dall'epoca Nara (VIII secolo). "
            "Ogni regione ha la sua versione: il bianco delicato di Kyoto, il rosso intenso di Nagoya, "
            "il misto del Kanto. È un piatto essenziale che dimostra come pochi ingredienti, scelti bene, bastino."
        ),
        "procedimento": [
            "Prepara 500ml di dashi: lascia il kombu in acqua fredda 30 min, scalda fino a sobbollire e togli.",
            "Aggiungi i fiocchi di katsuobushi, lascia 2 minuti e filtra.",
            "Reidrata 5g di wakame in acqua fredda 5 minuti.",
            "Taglia il tofu silken a cubetti di 1cm, aggiungi al dashi caldo (mai bollente).",
            "Sciogli 30g di miso bianco in un mestolo di brodo prima di unirlo alla pentola.",
            "Completa con wakame e cipollotto a rondelle, servi subito."
        ],
        "youtube_url": "https://www.youtube.com/embed/dWuyKWFHoGY",
        "immagine_url": "/static/images/recipes/miso-shiru.jpg",
        "ingredienti": [
            ("Brodo dashi", "500ml", False),
            ("Miso bianco", "30g", False),
            ("Tofu", "100g", False),
            ("Wakame", "5g", False),
            ("Cipollotto", "1", False),
            ("Kombu", "10g", True),
            ("Katsuobushi", "10g", True),
        ],
    },
    {
        "nome_jp": "卵焼き (Tamagoyaki)",
        "nome_it": "Frittata arrotolata dolce-salata",
        "regione": "Tutto il Giappone",
        "categoria": "uova",
        "difficolta": 2,
        "tempo_minuti": 20,
        "porzioni": 2,
        "nota_storica": (
            "Il tamagoyaki nasce nel periodo Edo come piatto raffinato di sushi-ya. "
            "La sua tecnica di cottura a strati, su una padella rettangolare chiamata makiyakinabe, "
            "è uno dei test classici per valutare un cuoco di sushi. Oggi è la base di colazioni e bento, "
            "amato per il suo equilibrio tra salato (shoyu) e dolce (mirin, zucchero)."
        ),
        "procedimento": [
            "Sbatti 3 uova con 1 cucchiaio di mirin, 1 di shoyu, 1 cucchiaino di zucchero, 2 di dashi.",
            "Scalda la padella, ungi con olio.",
            "Versa un terzo del composto, quando si rapprende arrotola verso di te.",
            "Sposta il rotolo, ungi di nuovo, versa altro composto sollevando il rotolo per farlo scorrere sotto.",
            "Ripeti fino ad esaurimento. Lascia raffreddare 2 minuti, taglia in tranci di 2cm."
        ],
        "youtube_url": "https://www.youtube.com/embed/7WBlBMpRSjA",
        "immagine_url": "/static/images/recipes/tamagoyaki.jpg",
        "ingredienti": [
            ("Uovo", "3", False),
            ("Mirin", "15ml", False),
            ("Salsa di soia (shoyu)", "10ml", False),
            ("Zucchero", "5g", False),
            ("Brodo dashi", "30ml", True),
        ],
    },
    {
        "nome_jp": "餃子 (Gyoza)",
        "nome_it": "Ravioli di maiale e cavolo",
        "regione": "Utsunomiya (Tochigi)",
        "categoria": "fritti",
        "difficolta": 2,
        "tempo_minuti": 60,
        "porzioni": 4,
        "nota_storica": (
            "I gyoza arrivano in Giappone con i soldati di ritorno dalla Manciuria nel secondo dopoguerra. "
            "La cittadina di Utsunomiya, dove molti reduci tornarono, è oggi considerata la capitale del gyoza. "
            "La versione giapponese si distingue per la cottura yaki-gyoza: prima fritta, "
            "poi cotta a vapore con un coperchio, ottenendo una crosta croccante e un cuore morbido."
        ),
        "procedimento": [
            "Trita 200g di cavolo cappuccio con un pizzico di sale, lascia spurgare 10 min, strizza.",
            "Mescola con 200g di macinato di maiale, 1 spicchio d'aglio grattugiato, zenzero, shoyu, sake, olio di sesamo.",
            "Disponi un cucchiaino di ripieno al centro di ogni gyoza wrapper, sigilla bagnando i bordi e formando pieghe.",
            "Scalda olio in padella, disponi i gyoza in cerchio e fai dorare il fondo 2 min.",
            "Aggiungi 80ml d'acqua, copri e cuoci a vapore 6 min finché evapora.",
            "Servi subito con salsa di shoyu, aceto di riso e olio di sesamo."
        ],
        "youtube_url": "https://www.youtube.com/embed/XXqW1NoXzzQ",
        "immagine_url": "https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=1200&q=80",
        "ingredienti": [
            ("Gyoza wrappers", "30 sfoglie", False),
            ("Maiale (lombo)", "200g", False),
            ("Cavolo cappuccio", "200g", False),
            ("Salsa di soia (shoyu)", "20ml", False),
            ("Sake da cucina", "10ml", False),
            ("Olio di sesamo", "5ml", False),
            ("Zenzero", "10g", False),
            ("Aceto di riso", "30ml", True),
        ],
    },
    {
        "nome_jp": "カツ丼 (Katsudon)",
        "nome_it": "Cotoletta di maiale su riso",
        "regione": "Tokyo",
        "categoria": "riso",
        "difficolta": 2,
        "tempo_minuti": 35,
        "porzioni": 2,
        "nota_storica": (
            "Il katsudon nasce nel 1921, secondo la tradizione, in un ristorante di Waseda a Tokyo. "
            "Mette insieme due icone della cucina yōshoku — il tonkatsu (cotoletta) e il donburi — "
            "in un piatto unico generoso. È il pasto classico degli studenti universitari e degli atleti "
            "prima di un esame o di una gara: katsu si scrive come 'vincere', e l'omofonia è considerata di buon auspicio."
        ),
        "procedimento": [
            "Batti la fetta di lombo a 1cm, sala, infarina, passa nell'uovo e nel panko.",
            "Friggi a 170°C per 4 minuti per lato, scola e affetta in tranci di 2cm.",
            "In una padella scalda 100ml di dashi con 30ml shoyu, 30ml mirin, 1 cucchiaino di zucchero.",
            "Aggiungi cipolla affettata e cuoci 3 min, adagia il tonkatsu sopra.",
            "Versa 2 uova sbattute, copri e cuoci 1 min finché l'uovo è appena rappreso.",
            "Servi sopra una ciotola di riso caldo, completa con cipollotto e shichimi."
        ],
        "youtube_url": "https://www.youtube.com/embed/-MstbqVUavY",
        "immagine_url": "/static/images/recipes/katsudon.jpg",
        "ingredienti": [
            ("Maiale (lombo)", "300g", False),
            ("Panko", "100g", False),
            ("Uovo", "3", False),
            ("Riso shari (japonica)", "300g", False),
            ("Brodo dashi", "100ml", False),
            ("Salsa di soia (shoyu)", "30ml", False),
            ("Mirin", "30ml", False),
            ("Cipollotto", "1", True),
            ("Togarashi (shichimi)", "q.b.", True),
        ],
    },
    {
        "nome_jp": "豚骨ラーメン (Tonkotsu Ramen)",
        "nome_it": "Ramen di brodo di maiale",
        "regione": "Hakata, Fukuoka",
        "categoria": "noodles",
        "difficolta": 3,
        "tempo_minuti": 720,
        "porzioni": 4,
        "nota_storica": (
            "Il tonkotsu ramen nasce a Kurume, prefettura di Fukuoka, nel 1937. "
            "Si caratterizza per il brodo bianco e cremoso, ottenuto bollendo per 12 ore "
            "ossa di maiale (in particolare zampetti e teste). Hakata, quartiere di Fukuoka, "
            "ne ha fatto il proprio simbolo, servendolo con noodles sottili (hosomen) e "
            "la possibilità di ordinare 'kaedama', cioè un secondo giro di pasta nel brodo."
        ),
        "procedimento": [
            "Fai sbollentare 1.5kg di ossa di maiale 10 minuti, sciacqua sotto acqua fredda.",
            "Riempile in una pentola capiente, copri d'acqua, porta a ebollizione vigorosa.",
            "Mantieni il bollore costante per 10-12 ore, rabboccando acqua: il brodo deve diventare bianco.",
            "Filtra. Prepara il tare con shoyu, sale e olio di sesamo.",
            "Lessa 200g di noodles ramen sottili 1 min, scola.",
            "Componi: tare in fondo, brodo bollente, noodles, chashu di maiale, kikurage, cipollotto, sesamo."
        ],
        "youtube_url": "https://www.youtube.com/embed/tJNDgOu7VYA",
        "immagine_url": "https://images.unsplash.com/photo-1591814468924-caf88d1232e1?w=1200&q=80",
        "ingredienti": [
            ("Ramen noodles", "400g", False),
            ("Maiale (lombo)", "500g", False),
            ("Salsa di soia (shoyu)", "60ml", False),
            ("Sale", "20g", False),
            ("Olio di sesamo", "15ml", False),
            ("Cipollotto", "2", False),
            ("Sesamo bianco", "10g", True),
        ],
    },
    {
        "nome_jp": "天ぷら (Tempura)",
        "nome_it": "Frittura leggera di pesce e verdure",
        "regione": "Nagasaki / Tokyo",
        "categoria": "fritti",
        "difficolta": 2,
        "tempo_minuti": 40,
        "porzioni": 2,
        "nota_storica": (
            "La tempura ha origini portoghesi: arriva a Nagasaki nel XVI secolo con i missionari gesuiti, "
            "che durante i tempora (le tempora quattuor) friggevano verdure e pesce. "
            "I giapponesi ne fanno un'arte: pastella ghiacciata, olio a 180°C, ingredienti di stagione. "
            "A Tokyo, nel periodo Edo, la tempura diventa street food servito su stuzzicadenti, antenata del bento moderno."
        ),
        "procedimento": [
            "Tieni la pastella in frigo: mescola 100g di farina per tempura con 150ml d'acqua ghiacciata, lasciando grumi.",
            "Sbuccia i gamberi lasciando la coda e incidi il dorso per evitare che si arriccino.",
            "Affetta cipolla, melanzana, patata dolce, fiore di zucca, shiitake.",
            "Riscalda olio a 180°C; immergi gli ingredienti uno alla volta nella pastella.",
            "Friggi 2-3 min ciascuno finché galleggiano dorati, scola su carta assorbente.",
            "Servi subito con tsuyu (dashi, shoyu, mirin) e daikon grattugiato."
        ],
        "youtube_url": "https://www.youtube.com/embed/v8t0iqd_3hc",
        "immagine_url": "/static/images/recipes/tempura.jpg",
        "ingredienti": [
            ("Farina per tempura", "100g", False),
            ("Gamberi", "8", False),
            ("Shiitake", "4", False),
            ("Daikon", "100g", True),
            ("Brodo dashi", "200ml", False),
            ("Salsa di soia (shoyu)", "30ml", False),
            ("Mirin", "30ml", False),
        ],
    },
    {
        "nome_jp": "お好み焼き (Okonomiyaki)",
        "nome_it": "Frittata di cavolo 'come ti pare'",
        "regione": "Osaka",
        "categoria": "fritti",
        "difficolta": 1,
        "tempo_minuti": 30,
        "porzioni": 2,
        "nota_storica": (
            "Il nome significa 'cucinato come ti pare' (okonomi = preferenza, yaki = grigliato). "
            "Discende dal funoyaki di epoca Edo, ma la versione moderna esplode dopo la Seconda Guerra Mondiale "
            "ad Osaka, dove la scarsità di riso costringe a usare farina e cavolo. "
            "Hiroshima ha la sua variante stratificata; quella di Osaka mescola tutto in unico impasto: "
            "è l'icona del cibo conviviale, cotto su teppan davanti agli ospiti."
        ),
        "procedimento": [
            "Prepara la pastella: 120g farina, 150ml dashi, 2 uova, un cucchiaino di sale.",
            "Aggiungi 300g di cavolo cappuccio tagliato finissimo, cipollotto, tenkasu (briciole di tempura).",
            "Scalda una padella antiaderente, ungi appena, versa metà composto formando un disco di 2cm.",
            "Adagia sopra fette di pancetta o gamberi. Cuoci 4 min coperto, gira con cura.",
            "Cuoci altri 4 min, completa con salsa okonomi, maionese, katsuobushi e aonori.",
            "Servi subito sul piatto caldo."
        ],
        "youtube_url": "https://www.youtube.com/embed/PzkZ1AltMoA",
        "immagine_url": "https://images.unsplash.com/photo-1607330289024-1535c6b4e1c1?w=1200&q=80",
        "ingredienti": [
            ("Cavolo cappuccio", "300g", False),
            ("Uovo", "2", False),
            ("Brodo dashi", "150ml", False),
            ("Maiale (lombo)", "100g", True),
            ("Cipollotto", "1", False),
            ("Katsuobushi", "5g", True),
            ("Salsa di soia (shoyu)", "20ml", True),
        ],
    },
    {
        "nome_jp": "焼き鳥 (Yakitori)",
        "nome_it": "Spiedini di pollo alla griglia",
        "regione": "Tokyo",
        "categoria": "spiedini",
        "difficolta": 2,
        "tempo_minuti": 30,
        "porzioni": 2,
        "nota_storica": (
            "Lo yakitori entra nei costumi giapponesi solo nel periodo Meiji, "
            "quando si abolisce il divieto di mangiare carne in vigore da secoli per ragioni buddiste. "
            "Diventa cibo da yatai (banchetti) e izakaya: ogni parte del pollo trova il suo spiedino, "
            "dal petto al cuore (hatsu) alla pelle (kawa). La salsa tare, addensata sui carboni binchotan, "
            "definisce il sapore: dolce, salata, profumata di sake e mirin."
        ),
        "procedimento": [
            "Taglia 300g di cosce di pollo a cubi di 2cm, alterna con cipollotto sugli spiedini.",
            "Prepara il tare: 60ml shoyu, 60ml mirin, 30ml sake, 20g zucchero — riduci 5 min.",
            "Sala leggermente gli spiedini e cuoci sulla griglia caldissima 2 min per lato.",
            "Pennella con il tare, gira, pennella ancora: ripeti 3-4 passaggi.",
            "Servi subito con togarashi e una birra ghiacciata."
        ],
        "youtube_url": "https://www.youtube.com/embed/7Lx5o_25Vyc",
        "immagine_url": "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=1200&q=80",
        "ingredienti": [
            ("Pollo", "300g", False),
            ("Cipollotto", "2", False),
            ("Salsa di soia (shoyu)", "60ml", False),
            ("Mirin", "60ml", False),
            ("Sake da cucina", "30ml", False),
            ("Zucchero", "20g", False),
            ("Togarashi (shichimi)", "q.b.", True),
        ],
    },
    {
        "nome_jp": "ちらし寿司 (Chirashi-zushi)",
        "nome_it": "Sushi sparso in ciotola",
        "regione": "Kyoto",
        "categoria": "riso",
        "difficolta": 2,
        "tempo_minuti": 45,
        "porzioni": 2,
        "nota_storica": (
            "Il chirashi-zushi ('sushi sparso') è il piatto delle feste familiari, "
            "in particolare dell'Hinamatsuri (festa delle bambine, 3 marzo). "
            "Nasce nella regione del Kansai come modo informale di servire il sushi senza arrotolarlo. "
            "Su un letto di riso condito si dispongono pesce, frittata, alghe, semi: ogni famiglia ha la propria versione, "
            "e i bambini imparano a riconoscere gli ingredienti come una piccola lezione di cultura."
        ),
        "procedimento": [
            "Cuoci 300g di riso shari, condisci con 60ml aceto di riso, 30g zucchero, 5g sale.",
            "Lascia raffreddare il riso ventilandolo con un ventaglio (uchiwa).",
            "Prepara una tamagoyaki sottile e tagliala a julienne (kinshi tamago).",
            "Affetta 200g di salmone o tonno crudo a fettine sottili.",
            "Disponi il riso in una ciotola larga, distribuisci pesce, frittata, edamame, daikon, nori.",
            "Decora con sesamo, gari (zenzero in agrodolce) e wasabi."
        ],
        "youtube_url": "https://www.youtube.com/embed/Z2Jq1vU7Tlk",
        "immagine_url": "/static/images/recipes/chirashi.jpg",
        "ingredienti": [
            ("Riso shari (japonica)", "300g", False),
            ("Aceto di riso", "60ml", False),
            ("Zucchero", "30g", False),
            ("Sale", "5g", False),
            ("Uovo", "2", False),
            ("Edamame", "100g", True),
            ("Sesamo bianco", "10g", True),
            ("Nori", "1 foglio", True),
        ],
    },
    {
        "nome_jp": "餅 (Mochi)",
        "nome_it": "Tortini di riso glutinoso",
        "regione": "Tutto il Giappone",
        "categoria": "dolci",
        "difficolta": 2,
        "tempo_minuti": 60,
        "porzioni": 6,
        "nota_storica": (
            "Il mochi accompagna il capodanno giapponese (shōgatsu) da oltre mille anni: "
            "il rito del mochitsuki — pestare a mano il riso glutinoso cotto a vapore — "
            "è una celebrazione comunitaria, un modo per augurare prosperità all'anno nuovo. "
            "I kagami-mochi (due dischi sovrapposti con un mandarino in cima) decorano le case a gennaio. "
            "Oggi il mochi si fa anche con il mochiko, una farina che semplifica la preparazione casalinga."
        ),
        "procedimento": [
            "Mescola 200g di farina di riso glutinoso (mochiko), 50g di zucchero, 250ml d'acqua.",
            "Cuoci a microonde per 2 minuti, mescola, altri 2 minuti, mescola di nuovo.",
            "Cosparti il piano di lavoro con fecola di patate, rovescia il composto.",
            "Stendi a 1cm e ritaglia dischi di 8cm.",
            "Riempi ogni disco con un cucchiaino di anko, sigilla a fagottino.",
            "Spolvera con altra fecola, servi a temperatura ambiente entro la giornata."
        ],
        "youtube_url": "https://www.youtube.com/embed/Bba-O5oitvQ",
        "immagine_url": "/static/images/recipes/mochi.jpg",
        "ingredienti": [
            ("Farina di riso glutinoso (mochiko)", "200g", False),
            ("Anko (pasta di azuki)", "150g", False),
            ("Zucchero", "50g", False),
        ],
    },
]


# ---------------------------------------------------------------------------
# SHOPS (6) — Milano + online
# ---------------------------------------------------------------------------
SHOPS = [
    {"nome": "Kathay", "indirizzo": "Via Rosmini 4, 20154 Milano",
     "tipo": "entrambi", "latitudine": 45.4847, "longitudine": 9.1808,
     "sito_web": "https://www.kathay.it",
     "specialita": "Storica drogheria asiatica con vasta selezione di prodotti giapponesi: salse, alghe, ramen, mochi."},
    {"nome": "Tokyo Express Market", "indirizzo": "Via Lecco 15, 20124 Milano",
     "tipo": "fisico", "latitudine": 45.4793, "longitudine": 9.2068,
     "sito_web": "",
     "specialita": "Mini market dedicato al Giappone: alimentari freschi, surgelati, dolci, riviste."},
    {"nome": "Kazoku", "indirizzo": "Via Paolo Sarpi 9, 20154 Milano",
     "tipo": "fisico", "latitudine": 45.4810, "longitudine": 9.1769,
     "sito_web": "",
     "specialita": "Negozio nel cuore della Chinatown di Milano: prodotti fermentati, miso, sake, riso."},
    {"nome": "Asia Market", "indirizzo": "Via Bramante 9, 20154 Milano",
     "tipo": "fisico", "latitudine": 45.4827, "longitudine": 9.1773,
     "sito_web": "",
     "specialita": "Punto di riferimento per ortaggi asiatici, daikon, shiitake freschi, tofu artigianale."},
    {"nome": "Nishiki Market Italia", "indirizzo": "Vendita online — spedisce in tutta Italia",
     "tipo": "online", "latitudine": 45.4642, "longitudine": 9.1900,
     "sito_web": "https://www.nishikimarket.it",
     "specialita": "Specialista online: katsuobushi, miso artigianale, mirin di qualità, dolci tradizionali."},
    {"nome": "Japan Italian Bridge", "indirizzo": "Vendita online — spedizioni Italia/UE",
     "tipo": "online", "latitudine": 45.4642, "longitudine": 9.1900,
     "sito_web": "https://www.japanitalianbridge.com",
     "specialita": "Importatore di prodotti diretti dal Giappone, ottimo per ingredienti di nicchia e snack."},
]


def run():
    app = create_app()
    with app.app_context():
        # Wipe and recreate
        if os.path.exists(DB_PATH):
            os.remove(DB_PATH)
            print(f"[seed] removed old DB at {DB_PATH}")

        db.create_all()

        # Insert ingredients
        ing_by_name = {}
        for entry in INGREDIENTS:
            ing = Ingredient(**entry)
            db.session.add(ing)
            db.session.flush()
            ing_by_name[entry["nome"]] = ing
        print(f"[seed] inserted {len(INGREDIENTS)} ingredients")

        # Insert shops
        for entry in SHOPS:
            db.session.add(Shop(**entry))
        print(f"[seed] inserted {len(SHOPS)} shops")

        # Insert recipes + their ingredients
        for entry in RECIPES:
            ingredienti = entry.pop("ingredienti")
            entry["procedimento"] = json.dumps(entry["procedimento"], ensure_ascii=False)
            r = Recipe(**entry)
            db.session.add(r)
            db.session.flush()
            for nome, quantita, opzionale in ingredienti:
                ing = ing_by_name.get(nome)
                if not ing:
                    raise RuntimeError(f"Ingrediente non trovato nel catalogo: {nome}")
                db.session.add(RecipeIngredient(
                    recipe_id=r.id,
                    ingredient_id=ing.id,
                    quantita=quantita,
                    opzionale=opzionale,
                ))
        print(f"[seed] inserted {len(RECIPES)} recipes")

        db.session.commit()
        print("[seed] done — casa_gohan.db ready")


if __name__ == "__main__":
    run()
