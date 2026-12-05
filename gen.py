#!/usr/bin/env python3
"""Render Friday 4 December 2026 world-news sheet, sand/purple edition."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, math

W = H = 1024
SAND = (238, 226, 196); PAPER = (250, 244, 224); INK = (24, 18, 28)
BLACK = (16, 13, 20); WINE = (92, 24, 48); WINE2 = (118, 34, 62)
PURPLE = (112, 62, 168); VIOLET = (150, 104, 205); GOLD = (214, 164, 62)
CREAM = (252, 246, 228); MUT = (96, 84, 78); RED = (190, 52, 44)
TEAL = (34, 120, 118); BLUE = (52, 92, 160); GREEN = (74, 128, 72)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERB = "DejaVuSerif-Bold.ttf"; SANSB = "DejaVuSans-Bold.ttf"; SANS = "DejaVuSans.ttf"
img = Image.new("RGB", (W, H), (232, 214, 170)); d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la", spacing=2):
    d.multiline_text((x, y), s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def para(x, y, s, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or font.size + 3
    for i, ln in enumerate(wrap(s, font, width)[:maxlines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(s, font, width)), maxlines) * lh

def chip(x, y, s, bg=PURPLE, fg=CREAM, size=11):
    f = F(SANSB, size); w = d.textlength(s, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + size + 8], 6, fill=bg)
    d.text((x + 7, y + 3), s, font=f, fill=fg); return x + w

# ---- 13 main stories: num, tag, headline, deck, motif, sky, accent
HEROES = [
 (1, "INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari",
  "Police Fri: 64 dead in the unrest series (mainly Dec 1-2), 69 injured, 11,111 displaced; Wamena alone 39 dead. Reuters · AP · OFFICIAL",
  "papua", (86, 128, 96), GOLD),
 (5, "IRAN · HORMUZ — CLAIM", "IRGC CLAIM: 3 tankers hit mines, burned",
  "Claimed Fri: 2 north of Khasab, 1 near Musandam, overnight. No ship names or casualties given; NOT independently verified. AP · Arab News",
  "tanker", (44, 66, 110), RED),
 (2, "RUSSIA · SAROV", "5 dead at nuclear-weapons research centre",
  "Thu-night blast disclosed Fri: gunpowder charge exploded in a conventional ammo unit; fire put out, radiation normal, no public threat. Reuters · AP",
  "factory", (70, 60, 92), GOLD),
]
MINI = [
 (4, "GAZA · AID", "Displacement sites are 'disaster zones'",
  "Winter committee Fri urges move to higher ground. 22,500 flooded/damaged tents figure was Thu. Anadolu · ANTARA", "tents", (150, 120, 80), BLUE),
 (3, "UKRAINE · WAR", "Ukraine says it hit Sverdlov explosives plant",
  "Overnight to Fri in Dzerzhinsk; also 53rd GRAU Arsenal. Governor: 2 industrial sites damaged by drones. Reuters · Ukraine General Staff", "drone", (60, 84, 120), GOLD),
 (6, "RUSSIA · UK / FRANCE", "Burnham-Macron transcript row deepens",
  "UK envoy Nigel Casey in Moscow Fri called the transcript fake; France summoned a senior Russian official in Paris. Reuters · AP", "flags", (96, 70, 110), CREAM),
 (7, "UNITED STATES · JOBS", "US payrolls fall 6,000 in November",
  "Released Fri vs +90,000 forecast; jobless rate 4.1% to 4.0% as workforce shrank. October revised to +144,000. Reuters · BLS", "chartdown", (52, 92, 120), RED),
 (8, "INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
  "Fri MPC vote 5-1, from 5.50%. October retail inflation 6.09%, above the 6% cap; stance 'calibrated tightening'. RBI · Reuters", "bank", (140, 96, 60), GOLD),
 (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
  "Friday snapshot about $51,100, lowest since Aug 2024; US spot Bitcoin ETFs lost $715.6m on Thursday. CoinDesk · Reuters", "coin", (44, 44, 70), GOLD),
 (10, "TECH · OPENAI", "OpenAI revenue about $50bn, flat",
  "WSJ Fri: annualised to November, flat about 2 months, nearly 20% below Q4 internal target; Nvidia about -4% early. WSJ · Investopedia", "chip", (40, 90, 96), VIOLET),
 (11, "SOUTH KOREA · COURTS", "Yoon sentence cut from 30 to 23 years",
  "Seoul appeals court Fri in North Korea drone case; Kim Yong-hyun also 23 years, Yeo In-hyung 10 years. Reuters · Yonhap", "gavel", (110, 84, 70), CREAM),
 (12, "NORTH KOREA · SUBMARINE", "Nuclear sub exterior nears completion",
  "South Korean military intel Fri: 8,700-ton first nuclear-powered sub in final construction stage; reactor and service date unclear. Reuters · Yonhap", "sub", (36, 70, 96), TEAL),
 (13, "SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
  "Fri toward Riyadh region, second straight night. Debris that injured four people was Thursday, not Friday. Al Jazeera · Gulf News/SPA", "missile", (120, 88, 58), RED),
]
ALSO = [
 (14, "OECD raises global growth forecast to 3.2% in 2026 and 3.3% in 2027-28, published Fri — OECD · Reuters"),
 (15, "EU anti-subsidy duties Fri: China tyres 23.89-24.01%, light thermal paper 28.8-70.5%, for five years — Reuters · MLex"),
 (16, "Mercosur leaders meet in Montevideo Fri amid Milei-Lula tension and collective-vs-solo trade debate — Reuters · CNA"),
 (17, "Abby Choi's ex-husband and two ex-in-laws found guilty Fri in Hong Kong, jailed for life — AP · BBC"),
 (18, "Ethiopia parliament Fri: amended constitution takes effect Dec 8; main amendment passed Thu Dec 3 — Abay Times/Fana · EthioAffairs/EBC"),
 (19, "France and UK lead Paris 'shadow fleet' conference Fri with about 40 nations; fuel-ship sanctions plan — Reuters · Le Monde"),
 (20, "Estonia FM Tsahkna, interview out Fri: Estonia will close Baltic Sea to Russia if it attacks EU/NATO — RND/Der Spiegel · Deutsche Welle"),
 (21, "Kyiv mayor declares Fri a day of mourning; city sometimes has 700 MW of 1,600 MW needed — Reuters · SRN News"),
 (22, "Bodies of four Syrian officers arrive in Damascus Fri; died Thu in Saudi Arabia, officially a training accident, other reports link a Houthi attack — SANA · Middle East Eye"),
 (23, "Trump Fri: does not expect Putin at Florida G20 Dec 14-15, but Russia will send a senior official — AP · New York Post"),
 (24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek five years and $2.25m fine; outcome unconfirmed at research cut-off — Reuters · AP"),
 (25, "Japan weighs five-year defence budget about 70 trillion yen ($439bn), above 43 trillion yen plan; final figure undecided — Reuters · Traders Union"),
 (26, "France Fri backs EU authorisation of Tesla assisted-driving tech ahead of Dec 15 vote — Reuters · CryptoBriefing"),
 (27, "Six EU public banks announce plan for at least 500m euro defence-infrastructure funds, possibly formed 2027 — Reuters · Euronext"),
 (28, "Tesla starts sending assisted-driving upgrade to some China models Fri; activation seen 2-6 weeks after delivery and package purchase — Reuters · CarNewsChina"),
 (29, "Kioxia files draft registration for US listing and announces buyback up to 25% of shares, 2.2 trillion yen, Fri — Reuters · Morningstar"),
 (30, "AirAsia announces Fri mandatory carbon surcharge RM2-RM15 per passenger on international flights from Jan 15 — Reuters · AFP"),
 (31, "Sensex closes Fri up 429.57 points (0.52%) at 83,796.94; Nifty up 50.40 at 25,698.90 — Hindu BusinessLine · TradeBrains"),
 (32, "European shares open lower Fri; STOXX 600 down 0.25% at 654.91 at 08:00 GMT after six rising sessions — Reuters · Sharecast"),
 (33, "Brent holds about $93 and gold about $3,735/oz in Friday snapshot amid US-Iran tension and safe-haven demand — Moneycontrol/TradingView · Hindu BusinessLine"),
 (34, "Verstappen fastest in Abu Dhabi GP FP1 Fri, 1:26.381; Leclerc +0.254s, Hamilton +0.292s — BBC · F1i"),
 (35, "Real Madrid announces Fri contract extension for captain Fede Valverde to 30 June 2031 — Real Madrid · Reuters"),
 (36, "Andhra chase 204/5 to beat Punjab 203/8 by five wickets Fri, reach first Syed Mushtaq Ali Trophy final — IANS · UniqueScores"),
 (37, "BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain for home series vs Sri Lanka Dec 13-27 — Reuters · ESPNcricinfo"),
 (38, "Captain Amarinder Singh leaves BJP and returns to Congress Fri after five years — Hindu BusinessLine · Devdiscourse"),
 (39, "Esther Wanja Muthoni, Kenyan mother earlier sentenced to 100 lashes in Saudi Arabia, arrives home with her baby Fri after verdict overturned Nov 28 — People Daily · PS Korir Sing'Oei statement"),
 (40, "M5.3 earthquake 12:47 UTC Fri, 113 km northwest of Lata, Solomon Islands, depth 10 km — USGS via EarthquakeToday · Mastodon Earth Alerts"),
 (41, "Baroda beat Vidarbha by seven wickets Fri, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets Live Scores · TechWordNews"),
]

def scene(x, y, w, h, motif, sky, acc):
    global d
    _main, _tmp = d, Image.new("RGB", (W, H), sky)
    d = ImageDraw.Draw(_tmp)
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=sky)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(30, 26, 34))
    cx, cy = x + w // 2, y + h // 2
    if motif in ("papua",):
        for i, px in enumerate(range(x + 8, x + w - 20, 34)):
            d.polygon([(px, y + h - 14), (px + 22, y + 16 + (i % 3) * 9), (px + 46, y + h - 14)], fill=(38, 74, 52))
            d.polygon([(px + 15, y + 30 + (i % 3) * 9), (px + 22, y + 16 + (i % 3) * 9), (px + 29, y + 30 + (i % 3) * 9)], fill=CREAM)
        for px in (cx - 34, cx - 8, cx + 18):
            d.ellipse([px, y + h - 34, px + 11, y + h - 23], fill=(238, 196, 150))
            d.rectangle([px + 1, y + h - 23, px + 10, y + h - 12], fill=PURPLE)
    elif motif in ("tanker", "sub"):
        d.rectangle([x, y + h - 30, x + w, y + h - 14], fill=(26, 62, 104))
        for px in range(x + 6, x + w - 16, 26):
            d.arc([px, y + h - 34, px + 24, y + h - 20], 180, 360, fill=(150, 196, 230), width=2)
        if motif == "tanker":
            d.polygon([(x + 22, y + h - 30), (x + w - 22, y + h - 30), (x + w - 40, y + h - 16), (x + 40, y + h - 16)], fill=(44, 40, 52))
            d.rectangle([x + w - 62, y + 18, x + w - 38, y + h - 30], fill=CREAM)
            for i, px in enumerate((cx - 52, cx - 18, cx + 14)):
                d.polygon([(px, y + h - 30), (px + 12, y + 12 + i * 7), (px + 26, y + h - 30)], fill=(238, 128, 40))
                d.polygon([(px + 7, y + h - 30), (px + 13, y + 26 + i * 7), (px + 20, y + h - 30)], fill=(250, 196, 70))
            d.ellipse([cx - 66, y + 6, cx - 30, y + 30], fill=(70, 66, 78)); d.ellipse([cx + 4, y + 4, cx + 44, y + 28], fill=(84, 80, 92))
        else:
            d.rounded_rectangle([x + 26, cy + 2, x + w - 26, cy + 26], 12, fill=(30, 34, 44))
            d.rectangle([cx - 16, cy - 16, cx + 14, cy + 4], fill=(30, 34, 44))
            d.line([cx + 2, cy - 16, cx + 2, cy - 30], fill=CREAM, width=3); d.line([cx + 2, cy - 30, cx + 16, cy - 30], fill=CREAM, width=3)
            d.polygon([(x + w - 28, cy + 14), (x + w - 12, cy), (x + w - 12, cy + 28)], fill=(30, 34, 44))
            for px in (cx - 56, cx - 30, cx + 30, cx + 54): d.ellipse([px, cy + 10, px + 8, cy + 18], fill=GOLD)
    elif motif in ("factory", "drone"):
        for px, ph in ((x + 18, 44), (x + 66, 58), (x + w - 70, 50)):
            d.rectangle([px, y + h - 14 - ph, px + 40, y + h - 14], fill=(52, 48, 62))
            for wy in range(y + h - 14 - ph + 8, y + h - 22, 13):
                for wx in range(px + 6, px + 34, 12): d.rectangle([wx, wy, wx + 6, wy + 7], fill=GOLD)
        d.rectangle([x + w - 34, y + 14, x + w - 22, y + h - 14], fill=(66, 60, 76))
        d.ellipse([cx - 30, y + 8, cx + 34, y + 46], fill=(238, 128, 40))
        d.ellipse([cx - 16, y + 16, cx + 20, y + 42], fill=(250, 206, 80))
        if motif == "drone":
            for dx, dy in ((-58, -18), (44, -24)):
                px, py = cx + dx, cy + dy
                d.line([px - 14, py - 8, px + 14, py + 8], fill=CREAM, width=3); d.line([px - 14, py + 8, px + 14, py - 8], fill=CREAM, width=3)
                d.ellipse([px - 6, py - 5, px + 6, py + 5], fill=INK)
    elif motif == "tents":
        d.rectangle([x, y + h - 26, x + w, y + h - 14], fill=(52, 96, 140))
        for i, px in enumerate(range(x + 14, x + w - 44, 52)):
            d.polygon([(px, y + h - 24), (px + 24, y + 18 + (i % 2) * 8), (px + 48, y + h - 24)], fill=CREAM if i % 2 else (214, 196, 164))
            d.polygon([(px + 17, y + h - 24), (px + 24, y + h - 40), (px + 31, y + h - 24)], fill=WINE)
        for px in range(x + 8, x + w - 16, 24): d.arc([px, y + h - 30, px + 22, y + h - 16], 180, 360, fill=(170, 210, 240), width=2)
    elif motif == "flags":
        for px, col in ((cx - 56, BLUE), (cx + 30, RED)):
            d.line([px, y + 12, px, y + h - 14], fill=CREAM, width=4)
            d.rectangle([px, y + 12, px + 44, y + 38], fill=col)
            d.rectangle([px, y + 25, px + 44, y + 38], fill=CREAM if col == BLUE else BLUE)
        d.polygon([(cx - 4, cy - 6), (cx + 10, cy + 4), (cx - 4, cy + 14), (cx - 18, cy + 4)], fill=GOLD)
    elif motif in ("chartdown", "coin", "chip", "bank"):
        if motif == "chartdown":
            pts = [(x + 18, y + 20), (cx - 30, y + 30), (cx, y + 26), (cx + 34, y + h - 34), (x + w - 20, y + h - 24)]
            d.line(pts, fill=RED, width=5)
            for px, py in pts: d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=CREAM)
            d.text((cx + 14, y + 8), "-6k", font=F(SANSB, 16), fill=CREAM, anchor="ma")
        elif motif == "coin":
            d.ellipse([cx - 34, y + 10, cx + 34, y + h - 18], fill=GOLD, outline=(160, 112, 30), width=4)
            d.text((cx, cy - 16), "B", font=F(SERB, 40), fill=(120, 80, 16), anchor="ma")
            d.line([(x + 16, y + 18), (cx - 44, cy), (x + 22, y + h - 22)], fill=RED, width=4)
        elif motif == "chip":
            d.rounded_rectangle([cx - 32, y + 14, cx + 32, y + h - 22], 8, fill=(28, 34, 44), outline=VIOLET, width=3)
            d.text((cx, cy - 13), "AI", font=F(SANSB, 26), fill=CREAM, anchor="ma")
            for px in range(cx - 26, cx + 28, 13):
                d.line([px, y + 14, px, y + 4], fill=VIOLET, width=3); d.line([px, y + h - 22, px, y + h - 12], fill=VIOLET, width=3)
        else:
            d.polygon([(x + 24, y + 30), (cx, y + 10), (x + w - 24, y + 30)], fill=CREAM)
            for px in range(x + 34, x + w - 30, 30): d.rectangle([px, y + 34, px + 13, y + h - 24], fill=CREAM)
            d.rectangle([x + 22, y + h - 24, x + w - 22, y + h - 14], fill=GOLD)
            d.text((cx + 12, y + 15), "6%", font=F(SANSB, 14), fill=WINE, anchor="ma")
    elif motif == "gavel":
        d.line([cx - 44, cy + 24, cx + 30, cy - 26], fill=(150, 104, 58), width=10)
        d.rounded_rectangle([cx + 8, cy - 44, cx + 58, cy - 18], 6, fill=(110, 72, 40))
        d.rectangle([x + 24, y + h - 24, x + w - 24, y + h - 15], fill=(90, 58, 34))
        d.text((x + 42, y + 10), "30>23", font=F(SANSB, 15), fill=CREAM)
    elif motif == "missile":
        d.line([x + 20, y + h - 20, cx + 40, y + 22], fill=CREAM, width=7)
        d.polygon([(cx + 40, y + 22), (cx + 62, y + 12), (cx + 50, y + 36)], fill=RED)
        for i in range(5): d.ellipse([x + 16 + i * 14, y + h - 26 - i * 11, x + 34 + i * 14, y + h - 12 - i * 11], fill=(200, 190, 180))
        d.ellipse([cx + 44, y + 4, cx + 84, y + 40], fill=(238, 150, 50)); d.ellipse([cx + 56, y + 12, cx + 76, y + 34], fill=(250, 210, 90))
    d.rounded_rectangle([x, y, x + w, y + h], 7, outline=acc, width=3)
    img.paste(_tmp.crop((x, y, x + w, y + h)), (x, y))
    d = _main

def card(x, y, w, h, story, hero=False):
    num, tag, head, deck, motif, sky, acc = story
    d.rounded_rectangle([x, y, x + w, y + h], 9, fill=(52, 36, 78) if hero else (PAPER if num % 2 else (66, 44, 96)), outline=GOLD if hero else PURPLE, width=2)
    if hero:
        scene(x + 6, y + 6, w - 12, 74, motif, sky, acc)
        d.ellipse([x + 10, y + 10, x + 40, y + 40], fill=PURPLE, outline=CREAM, width=2)
        d.text((x + 25, y + 15), str(num), font=F(SANSB, 16), fill=CREAM, anchor="ma")
        ty = y + 85
        d.text((x + 9, ty), tag, font=F(SANSB, 10), fill=GOLD); ty += 15
        ty = para(x + 9, ty, head, F(SERB, 16), w - 18, CREAM, lh=18, maxlines=3)
        para(x + 9, ty + 2, deck, F(SANS, 11), w - 18, (238, 230, 214), lh=13, maxlines=6)
    else:
        scene(x + 6, y + 6, 104, h - 12, motif, sky, acc)
        d.ellipse([x + 10, y + 10, x + 36, y + 36], fill=PURPLE, outline=CREAM, width=2)
        d.text((x + 23, y + 14), str(num), font=F(SANSB, 13), fill=CREAM, anchor="ma")
        tx, tw = x + 117, w - 126
        dark = (num % 2 == 0)
        d.text((tx, y + 6), tag, font=F(SANSB, 9), fill=GOLD if dark else WINE)
        ty = para(tx, y + 19, head, F(SERB, 13), tw, CREAM if dark else INK, lh=15, maxlines=2)
        para(tx, ty + 1, deck, F(SANS, 10), tw, (238, 230, 214) if dark else (52, 44, 48), lh=12, maxlines=4)

# concise ALSO wording so all 28 fit the wine panel readable
ALSO = [
 (14, "OECD raises global growth to 3.2% in 2026, 3.3% in 2027-28, out Fri — OECD · Reuters"),
 (15, "EU duties Fri: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 years — Reuters · MLex"),
 (16, "Mercosur leaders in Montevideo Fri amid Milei-Lula tension, trade debate — Reuters · CNA"),
 (17, "Abby Choi ex-husband, 2 ex-in-laws guilty Fri in Hong Kong, life jail — AP · BBC"),
 (18, "Ethiopia: amended constitution effective Dec 8; main amendment Thu — Abay Times/Fana · EBC"),
 (19, "France, UK lead Paris 'shadow fleet' talks Fri, about 40 nations — Reuters · Le Monde"),
 (20, "Estonia FM Fri: will close Baltic Sea to Russia if it attacks EU/NATO — RND/Spiegel · DW"),
 (21, "Kyiv mourning Fri; city sometimes 700 MW of 1,600 MW needed — Reuters · SRN News"),
 (22, "4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi, officially training accident — SANA · Middle East Eye"),
 (23, "Trump Fri: Putin not expected at Florida G20 Dec 14-15; Russia sends senior official — AP · NY Post"),
 (24, "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 years, $2.25m; outcome unconfirmed — Reuters · AP"),
 (25, "Japan weighs 5-year defence budget about 70tn yen ($439bn) vs 43tn plan; undecided — Reuters · Traders Union"),
 (26, "France Fri backs EU Tesla assisted-driving authorisation; vote Dec 15 — Reuters · CryptoBriefing"),
 (27, "Six EU public banks plan at least 500m euro defence funds, maybe 2027 — Reuters · Euronext"),
 (28, "Tesla sends assisted-driving upgrade to some China models Fri; activation 2-6 weeks — Reuters · CarNewsChina"),
 (29, "Kioxia files draft US listing; buyback up to 25%, 2.2tn yen, Fri — Reuters · Morningstar"),
 (30, "AirAsia carbon surcharge RM2-RM15 international from Jan 15, announced Fri — Reuters · AFP"),
 (31, "Sensex Fri +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BL · TradeBrains"),
 (32, "Europe shares open lower Fri; STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters · Sharecast"),
 (33, "Brent about $93, gold about $3,735/oz, Friday snapshot, US-Iran tension — Moneycontrol · Hindu BL"),
 (34, "Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i"),
 (35, "Real Madrid extends captain Valverde contract to 30 June 2031, Fri — Real Madrid · Reuters"),
 (36, "Andhra 204/5 beat Punjab 203/8 by 5 wickets Fri; first Syed Mushtaq Ali final — IANS · UniqueScores"),
 (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka Dec 13-27 — Reuters · ESPNcricinfo"),
 (38, "Amarinder Singh leaves BJP, returns to Congress Fri after five years — Hindu BL · Devdiscourse"),
 (39, "Esther Wanja Muthoni home in Kenya with baby Fri; Saudi lashing verdict overturned Nov 28 — People Daily · PS statement"),
 (40, "M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Islands, 10 km deep — USGS · EarthquakeToday"),
 (41, "Baroda 167/3 beat Vidarbha 162 by 7 wkts Fri; Sun final vs Andhra — Hollywoodbets·TechWordNews"),
]
SHORT_DECK = {
 4: "Winter committee Fri urges higher ground. 22,500 tents figure was Thu. Anadolu · ANTARA",
 3: "Overnight to Fri, Dzerzhinsk; also 53rd GRAU Arsenal; 2 sites damaged. Reuters · Ukraine GS",
 6: "UK envoy Casey in Moscow Fri: transcript fake. France summoned Russian official. Reuters · AP",
 7: "Released Fri vs +90,000 forecast; jobless 4.1% to 4.0%; Oct +144,000. Reuters · BLS",
 8: "Fri MPC 5-1 from 5.50%; Oct inflation 6.09% above 6% cap. RBI · Reuters",
 9: "Fri snapshot about $51,100, lowest since Aug 2024; ETFs lost $715.6m Thu. CoinDesk · Reuters",
 10: "WSJ Fri: annualised to Nov, flat 2 months, about 20% below Q4 target. WSJ · Investopedia",
 11: "Seoul court Fri, drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10. Reuters · Yonhap",
 12: "S Korean intel Fri: 8,700-ton sub exterior final stage; reactor unclear. Reuters · Yonhap",
 13: "Fri toward Riyadh, 2nd straight night. Debris injuring 4 was Thu. Al Jazeera · SPA",
}
MINI = [(n, t, h, SHORT_DECK[n], m, s, a) for n, t, h, d0, m, s, a in MINI]

# ---- masthead: black band on top
d.rectangle([0, 0, W, 86], fill=BLACK)
d.rectangle([0, 86, W, 92], fill=PURPLE)
d.text((16, 8), "FRIDAY 4 DECEMBER 2026", font=F(SERB, 40), fill=CREAM)
d.text((18, 56), "THE WORLD IN ONE DAY  ·  41 STORIES  ·  13 SCENES  ·  EVERY STORY SOURCED", font=F(SANSB, 14), fill=(216, 196, 240))
d.rounded_rectangle([842, 12, 1008, 74], 8, fill=WINE, outline=GOLD, width=2)
d.text((925, 18), "WORLD", font=F(SERB, 22), fill=CREAM, anchor="ma")
d.text((925, 44), "NEWS SHEET", font=F(SANSB, 13), fill=GOLD, anchor="ma")

# ---- left grid: 3 heroes, then 10 mini cards (2 x 5)
LX, LW = 10, 674
hw = (LW - 16) // 3
for i, s in enumerate(HEROES):
    card(LX + i * (hw + 8), 100, hw, 232, s, hero=True)
mw = (LW - 8) // 2
for i, s in enumerate(MINI):
    card(LX + (i % 2) * (mw + 8), 338 + (i // 2) * 94, mw, 88, s)

# ---- map (whole world) + DATE CHECK, bottom-left
MY = 812
d.rounded_rectangle([LX, MY, LX + 428, 962], 9, fill=SAND, outline=GOLD, width=2)
d.text((LX + 10, MY + 5), "WHERE IT HAPPENED — 13 MAIN STORIES", font=F(SANSB, 11), fill=WINE)
# rough continent polygons in a 408x86 box
ox, oy, sx, sy = LX + 10, MY + 28, 408 / 360.0, 112 / 150.0
def P(lon, lat): return (ox + (lon + 180) * sx, oy + (78 - lat) * sy)
LAND = [
 [(-168,66),(-140,70),(-110,68),(-85,66),(-78,62),(-64,52),(-70,44),(-76,36),(-81,26),(-90,20),(-97,16),(-104,20),(-114,30),(-124,42),(-132,56),(-152,60)],
 [(-80,9),(-64,11),(-52,4),(-44,-3),(-35,-8),(-40,-20),(-48,-28),(-57,-38),(-65,-45),(-69,-54),(-74,-50),(-73,-37),(-70,-20),(-75,-10),(-80,1)],
 [(-16,70),(0,62),(12,56),(24,58),(34,66),(52,68),(80,72),(112,74),(148,71),(178,66),(162,58),(142,50),(128,40),(122,32),(108,18),(100,8),(92,16),(80,10),(72,20),(58,26),(48,30),(36,36),(26,38),(12,44),(0,44),(-9,44),(-9,54)],
 [(-17,15),(-8,30),(10,34),(32,32),(44,12),(50,12),(42,-4),(36,-18),(28,-32),(18,-34),(12,-18),(9,-2),(-8,4)],
 [(113,-26),(114,-21),(122,-17),(130,-12),(136,-15),(142,-11),(146,-19),(150,-22),(153,-27),(150,-37),(145,-38),(140,-38),(135,-35),(129,-32),(124,-33),(118,-35),(115,-33)],
]
for poly in LAND: d.polygon([P(a, b) for a, b in poly], fill=(96, 64, 140), outline=(52, 36, 78))
PINS = {1:(140,-4),5:(58,25),2:(50,59),4:(29,29),3:(31,48),6:(40,62),7:(-98,39),8:(78,19),9:(-6,16),10:(-122,37),11:(131,34),12:(124,42),13:(45,20)}
for n, (lon, lat) in PINS.items():
    px, py = P(lon, lat)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=PURPLE, outline=CREAM, width=1)
    d.text((px, py - 6), str(n), font=F(SANSB, 9), fill=CREAM, anchor="ma")

DX = LX + 436
d.rounded_rectangle([DX, MY, LX + LW, 962], 9, fill=WINE, outline=GOLD, width=3)
d.text((DX + 9, MY + 6), "DATE CHECK", font=F(SERB, 17), fill=GOLD)
d.text((DX + 9, MY + 28), "NOT Friday news — Thu 3 Dec, kept out:", font=F(SANSB, 10), fill=CREAM)
para(DX + 9, MY + 44,
     "Gonzalez returns to Venezuela · Carney: Canada misses 2030 emissions target · Kyiv mall attack kills 4 · "
     "WMO strongest El Nino warning · Kim Jong Un leaves China · 1-tanker Hormuz claim (Fri claim is 3, unverified) · "
     "Gaza 22,500 tents figure · Houthi debris injures 4 in Riyadh · UBS billionaires report · Europa Clipper flyby. "
     "Sarov blast was Thu night, disclosed Fri; Papua toll announced Fri for Dec 1-2 unrest.",
     F(SANS, 10), LW - 436 - 18, CREAM, lh=12, maxlines=8)

# ---- right wine panel: ALSO 14-41
RX, RW = 694, 320
d.rounded_rectangle([RX, 100, RX + RW, 962], 10, fill=(138, 44, 74), outline=GOLD, width=2)
d.rounded_rectangle([RX + 6, 106, RX + RW - 6, 152], 8, fill=SAND)
d.text((RX + 14, 108), "ALSO ON FRIDAY", font=F(SERB, 21), fill=WINE)
d.text((RX + 14, 134), "28 more stories · numbers continue", font=F(SANSB, 11), fill=PURPLE)
d.line([RX + 14, 154, RX + RW - 14, 154], fill=GOLD, width=2)
yy = 160
for n, s in ALSO:
    d.ellipse([RX + 10, yy + 1, RX + 32, yy + 23], fill=PURPLE, outline=CREAM, width=1)
    d.text((RX + 21, yy + 4), str(n), font=F(SANSB, 10), fill=CREAM, anchor="ma")
    lines = wrap(s, F(SANS, 10), RW - 52)
    for i, ln in enumerate(lines[:3]):
        d.text((RX + 38, yy + i * 11), ln, font=F(SANS, 10), fill=CREAM)
    yy += max(2, min(3, len(lines))) * 11 + 4
    d.line([RX + 38, yy - 3, RX + RW - 12, yy - 3], fill=(150, 80, 104), width=1)

# ---- ticker at the bottom
d.rectangle([0, 970, W, H], fill=GOLD)
d.rectangle([0, 970, W, 975], fill=WINE)
d.text((14, 982), "TICKER  ·  PAPUA TOLL 64  ·  HORMUZ CLAIM UNVERIFIED  ·  US PAYROLLS -6,000  ·  RBI 6.00%  ·  BITCOIN ~$51,100 FRI  ·  BRENT ~$93  ·  GOLD ~$3,735",
       font=F(SANSB, 11), fill=BLACK)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
