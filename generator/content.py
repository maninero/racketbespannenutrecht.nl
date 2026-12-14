"""Page content: areas, service pages, strings, trust pages. NL first, EN twin."""

NAV = {
    "nl": [("Tarieven", "/wat-kost-racket-bespannen/"), ("Snaren", "/snaren/"), ("Werkwijze", "/werkwijze/"), ("Over Mike", "/over-mike/")],
    "en": [("Prices", "/en/racket-stringing-price/"), ("Strings", "/en/strings/"), ("How it works", "/en/how-it-works/"), ("About Mike", "/en/about-mike/")],
}

WA_NL = "https://wa.me/31682800063?text=Hoi%20Mike%2C%20ik%20wil%20mijn%20tennisracket%20laten%20bespannen.%20Kunnen%20we%20een%20afspraak%20maken%3F"
WA_EN = "https://wa.me/31682800063?text=Hi%20Mike%2C%20I%20would%20like%20to%20have%20my%20tennis%20racket%20strung.%20Could%20we%20arrange%20an%20appointment%3F"


def sec(h, *paras):
    return f"      <h2>{h}</h2>\n" + "\n".join(f"      {p if p.startswith('<') else '<p>' + p + '</p>'}" for p in paras)


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def placeholder(text):
    # Clearly marked: fill in or remove before publishing.
    return f'<!-- PLACEHOLDER: {text} --><div class="placeholder" role="note">{text}</div>'


# ---------------------------------------------------------------- areas
AREA_COMMON_NL = (
    "<p>Brengen en ophalen gaat op afspraak bij <strong>Europaplein 300 in Utrecht</strong>, op loopafstand van Utrecht Centraal (Jaarbeurszijde). "
    "Andere ophaal- en afleveropties zijn mogelijk in overleg met Mike. Er is geen winkel met vrije inloop: je stuurt eerst een WhatsApp, "
    "en je afspraak is definitief zodra Mike hem bevestigt.</p>"
)
AREA_COMMON_EN = (
    "<p>Drop-off and collection are by appointment at <strong>Europaplein 300 in Utrecht</strong>, within walking distance of Utrecht Centraal (Jaarbeurs side). "
    "Other collection and delivery arrangements are possible by agreement with Mike. There is no walk-in shop: send a WhatsApp first, "
    "and your appointment is confirmed once Mike agrees to it.</p>"
)
PRICE_NL = ("<p>Een volledige bespanning kost <strong>€27,50 tot €55 per racket</strong>, inclusief snaar, arbeid en btw. "
            "Service op dezelfde dag kost €5 extra, na bevestiging door Mike. Bekijk <a href=\"/wat-kost-racket-bespannen/\">alle tarieven</a> "
            "of <a href=\"/snaren/\">de snaren die Mike gebruikt</a>.</p>")
PRICE_EN = ("<p>A full restring costs <strong>€27.50 to €55 per racket</strong>, including strings, labour and VAT. "
            "Same-day service is €5 extra, after confirmation by Mike. See <a href=\"/en/racket-stringing-price/\">all prices</a> "
            "or <a href=\"/en/strings/\">the strings Mike uses</a>.</p>")


def area(key, place, nl_slug, en_slug, nl_route, en_route, nl_local, en_local, nl_faqs, en_faqs):
    return key, {
        "service": True, "area": place,
        "related": ["prijs", "dezelfde-dag", "hoe-vaak", "spanning"],
        "nl": {
            "path": f"/racket-bespannen-{nl_slug}/", "crumb": f"Racket bespannen {place}", "kicker": "In de buurt",
            "title": f"Racket bespannen {place} | Tennisracket bespannen bij Utrecht",
            "desc": f"Tennisracket laten bespannen vanuit {place}? Mike, KNLTB-tenniscoach, bespant in Utrecht (Europaplein). €27,50–€55 incl. snaar. Afspraak via WhatsApp.",
            "eyebrow": f"RACKET BESPANNEN · {place.upper()}",
            "h1": f"Racket bespannen<br><span>vanuit {place}.</span>", "h1_plain": f"Racket bespannen vanuit {place}",
            "intro": f"Speel je in {place} en is je snaar geknapt of voelt je bespanning niet meer goed? Mike bespant je tennisracket in Utrecht, met persoonlijk advies over snaar en spanning.",
            "body": "\n".join([
                sec(f"Van {place} naar Europaplein", nl_route),
                "      " + AREA_COMMON_NL,
                sec(f"Voor tennissers uit {place}", *nl_local),
                sec("Wat het kost", PRICE_NL),
            ]),
            "faqs": nl_faqs,
        },
        "en": {
            "path": f"/en/racket-stringing-{en_slug}/", "crumb": f"Racket stringing {place}", "kicker": "Nearby",
            "title": f"Racket stringing {place} | Tennis restringing near Utrecht",
            "desc": f"Need your tennis racket restrung near {place}? Mike, a KNLTB tennis coach, strings rackets in Utrecht (Europaplein). €27.50–€55 incl. strings. Book via WhatsApp.",
            "eyebrow": f"RACKET STRINGING · {place.upper()}",
            "h1": f"Racket stringing<br><span>from {place}.</span>", "h1_plain": f"Racket stringing from {place}",
            "intro": f"Playing in {place} and broke a string, or your strings just feel dead? Mike strings your tennis racket in Utrecht, with personal advice on strings and tension.",
            "body": "\n".join([
                sec(f"From {place} to Europaplein", en_route),
                "      " + AREA_COMMON_EN,
                sec(f"For players from {place}", *en_local),
                sec("What it costs", PRICE_EN),
            ]),
            "faqs": en_faqs,
        },
    }


AREAS = dict([
    area("leidsche-rijn", "Leidsche Rijn", "leidsche-rijn", "leidsche-rijn",
         "Leidsche Rijn ligt direct aan de westkant van Utrecht. Met de fiets ben je via de Dafne Schippersbrug of de Leidsche Rijntunnel snel aan de Jaarbeurszijde; met de trein rijd je vanaf station Utrecht Leidsche Rijn of Utrecht Terwijde in een paar minuten naar Utrecht Centraal. Daarvandaan is het een korte wandeling naar Europaplein.",
         "Leidsche Rijn lies right on the western edge of Utrecht. By bike you reach the Jaarbeurs side quickly via the Dafne Schippers bridge or the Leidsche Rijn tunnel; by train it is a few minutes from Utrecht Leidsche Rijn or Utrecht Terwijde station to Utrecht Centraal, then a short walk to Europaplein.",
         ["Leidsche Rijn is een jonge wijk met veel gezinnen, dus Mike bespant hier vaak juniorrackets en rackets van ouders die zelf weer zijn gaan spelen. Voor juniors en beginners kiest hij meestal een soepele snaar en een spanning die vergevingsgezind aanvoelt. Lees meer in <a href=\"/racket-bespannen-beginners-junioren/\">bespannen voor beginners en junioren</a>.",
          "Speel je competitie en wil je je racket klaar hebben voor het weekend? Stuur dan aan het begin van de week een bericht, dan plannen jullie het brengen en ophalen rond je wedstrijd."],
         ["Leidsche Rijn is a young district with many families, so Mike often strings junior rackets and rackets of parents who have picked up the game again. For juniors and beginners he usually chooses a soft string and a forgiving tension. Read more in <a href=\"/en/racket-stringing-beginners-juniors/\">stringing for beginners and juniors</a>.",
          "Playing league matches and need your racket ready for the weekend? Send a message early in the week and plan drop-off and collection around your match."],
         [("Hoe ver is Europaplein vanaf Leidsche Rijn?", "Leidsche Rijn grenst aan de Jaarbeurszijde van Utrecht. Met de fiets of de trein ben je er meestal binnen een kwartier, afhankelijk van waar je woont."),
          ("Kan ik ook een juniorracket laten bespannen?", "Ja. Mike bespant ook juniorrackets en adviseert een snaar en spanning die passen bij een jonge speler. Het tarief hangt af van de snaar.")],
         [("How far is Europaplein from Leidsche Rijn?", "Leidsche Rijn borders the Jaarbeurs side of Utrecht. By bike or train you are usually there within fifteen minutes, depending on where you live."),
          ("Can I have a junior racket strung?", "Yes. Mike also strings junior rackets and recommends strings and tension that suit a young player. The price depends on the strings.")]),
    area("vleuten", "Vleuten", "vleuten", "vleuten",
         "Vanaf station Vleuten rijdt de trein in ongeveer tien minuten naar Utrecht Centraal. Op de fiets ben je via Leidsche Rijn ongeveer een halfuur onderweg. Vanaf de Jaarbeurszijde van Utrecht Centraal loop je in een paar minuten naar Europaplein.",
         "From Vleuten station the train takes around ten minutes to Utrecht Centraal. By bike it is roughly half an hour through Leidsche Rijn. From the Jaarbeurs side of Utrecht Centraal, Europaplein is a few minutes' walk.",
         ["Veel spelers uit Vleuten en De Meern reizen dagelijks via Utrecht Centraal. Dan is het handig om je racket 's ochtends op weg naar je werk te brengen en op de terugweg op te halen. Dat kan met <a href=\"/racket-bespannen-dezelfde-dag/\">service op dezelfde dag</a> (+€5), als Mike dat bevestigt.",
          "Twijfel je welke snaar je nodig hebt? Stuur het merk en model van je racket mee in je WhatsApp en vertel hoe je speelt. Mike adviseert vooraf, zodat je bij het brengen niets meer hoeft te kiezen."],
         ["Many players from Vleuten and De Meern travel via Utrecht Centraal every day. That makes it easy to drop off your racket on the way to work and collect it on the way home. That is possible with <a href=\"/en/same-day-racket-stringing/\">same-day service</a> (+€5), if Mike confirms it.",
          "Not sure which strings you need? Include your racket's brand and model in your WhatsApp and tell Mike how you play. He advises in advance, so you have nothing left to decide at drop-off."],
         [("Kan ik mijn racket brengen op weg naar mijn werk?", "Vaak wel. Spreek een brengmoment af met Mike. Wil je hem dezelfde dag terug, vraag dan naar service op dezelfde dag (+€5); Mike bevestigt of dat lukt."),
          ("Bespant Mike ook in Vleuten zelf?", "Brengen en ophalen gaat op Europaplein 300 in Utrecht. Andere ophaal- en afleveropties zijn mogelijk in overleg.")],
         [("Can I drop off my racket on my way to work?", "Often, yes. Agree a drop-off time with Mike. If you want it back the same day, ask for same-day service (+€5); Mike confirms whether it is possible."),
          ("Does Mike string in Vleuten itself?", "Drop-off and collection are at Europaplein 300 in Utrecht. Other collection and delivery arrangements are possible by agreement.")]),
    area("zeist", "Zeist", "zeist", "zeist",
         "Zeist heeft geen eigen treinstation in het centrum, maar er rijden vaak bussen naar Utrecht Centraal. Met de auto ben je via de A28 in ongeveer twintig minuten bij de Jaarbeurszijde, buiten de spits. Op de fiets is het een flinke maar mooie rit van ongeveer drie kwartier.",
         "Zeist has no train station in its centre, but buses run frequently to Utrecht Centraal. By car it is about twenty minutes to the Jaarbeurs side via the A28, outside rush hour. By bike it is a longer but pleasant ride of around 45 minutes.",
         ["Omdat Zeist wat verder weg ligt, is het slim om brengen en ophalen in één keer te plannen. Vraag bij je bericht of het kan met <a href=\"/racket-bespannen-dezelfde-dag/\">service op dezelfde dag</a>, of breng twee rackets tegelijk mee als je er meer hebt. Andere ophaal- en afleveropties zijn mogelijk in overleg met Mike.",
          "Speel je vaak op gravel? Dan merk je sneller dat een bespanning slap wordt of dat een polyester snaar zijn spanning verliest. Lees <a href=\"/hoe-vaak-racket-bespannen/\">hoe vaak je je racket moet laten bespannen</a>."],
         ["Because Zeist is a bit further away, plan drop-off and collection in one go. Ask in your message whether <a href=\"/en/same-day-racket-stringing/\">same-day service</a> is possible, or bring two rackets at once if you have more. Other collection and delivery arrangements are possible by agreement with Mike.",
          "Do you play a lot on clay? Then you will notice sooner when strings go dead or a polyester string loses its tension. Read <a href=\"/en/how-often-restring-racket/\">how often to restring your racket</a>."],
         [("Is er een ophaaloptie voor Zeist?", "De standaard is brengen en ophalen op Europaplein 300 in Utrecht, op afspraak. Andere ophaal- en afleveropties zijn mogelijk in overleg met Mike; vraag ernaar in je WhatsApp."),
          ("Kan ik twee rackets tegelijk laten bespannen?", "Ja. Het tarief geldt per racket en hangt af van de snaar. Mike kan beide rackets hetzelfde bespannen, zodat ze gelijk aanvoelen.")],
         [("Is there a collection option for Zeist?", "The standard is drop-off and collection at Europaplein 300 in Utrecht, by appointment. Other arrangements are possible by agreement with Mike; ask in your WhatsApp."),
          ("Can I have two rackets strung at once?", "Yes. The price is per racket and depends on the strings. Mike can string both the same way so they feel identical.")]),
    area("nieuwegein", "Nieuwegein", "nieuwegein", "nieuwegein",
         "Vanuit Nieuwegein rijdt de sneltram naar Utrecht Centraal; vandaar loop je door het station naar de Jaarbeurszijde en Europaplein. Op de fiets volg je het Merwedekanaal richting Kanaleneiland en ben je in ongeveer twintig tot dertig minuten bij Europaplein.",
         "From Nieuwegein the tram runs to Utrecht Centraal; from there you walk through the station to the Jaarbeurs side and Europaplein. By bike you follow the Merwede canal via Kanaleneiland and reach Europaplein in about twenty to thirty minutes.",
         ["Nieuwegein ligt aan de zuidkant van Utrecht, en Europaplein ligt juist aan die kant van de stad. Daardoor is het voor veel spelers uit Nieuwegein een korte rit, zeker op de fiets langs het kanaal.",
          "Speel je meerdere keren per week? Dan gaat een bespanning sneller achteruit dan je denkt. Mike kijkt met je mee naar een snaar die langer goed blijft, of juist naar een comfortabelere optie als je armklachten hebt. Zie <a href=\"/snaren-tenniselleboog/\">snaren bij een tenniselleboog</a>."],
         ["Nieuwegein lies on the south side of Utrecht, and Europaplein is on that side of the city too. For many players from Nieuwegein that makes it a short trip, especially by bike along the canal.",
          "Playing several times a week? Then strings wear out faster than you might think. Mike can help you find a string that lasts longer, or a more comfortable option if you have arm complaints. See <a href=\"/en/strings-for-tennis-elbow/\">strings for tennis elbow</a>."],
         [("Hoe kom ik vanuit Nieuwegein het snelst bij Europaplein?", "Op de fiets langs het Merwedekanaal, of met de sneltram naar Utrecht Centraal en dan een korte wandeling naar de Jaarbeurszijde."),
          ("Moet ik vooraf een snaar kiezen?", "Nee. Vertel Mike hoe je speelt en wat je van je huidige bespanning vindt. Hij adviseert je persoonlijk.")],
         [("What is the quickest way from Nieuwegein to Europaplein?", "By bike along the Merwede canal, or by tram to Utrecht Centraal and a short walk to the Jaarbeurs side."),
          ("Do I need to choose strings in advance?", "No. Tell Mike how you play and what you think of your current strings. He will advise you personally.")]),
    area("houten", "Houten", "houten", "houten",
         "Vanaf station Houten of Houten Castellum ben je met de sprinter in ongeveer tien minuten in Utrecht. Die treinen stoppen ook op station Utrecht Vaartsche Rijn, dat dicht bij Europaplein ligt. Op de fiets ben je via de fietsroutes langs Lunetten ongeveer een halfuur onderweg.",
         "From Houten or Houten Castellum station the sprinter takes about ten minutes into Utrecht. These trains also stop at Utrecht Vaartsche Rijn, which is close to Europaplein. By bike it is roughly half an hour via the cycle routes past Lunetten.",
         ["Houten is een echte fietsstad, en veel tennissers komen dan ook op de fiets met hun racket op de rug. Spreek een vast brengmoment af, dan ligt je racket klaar als je hem komt ophalen.",
          "Gaat het om een gebroken snaar vlak voor een wedstrijd? Lees eerst <a href=\"/snaar-geknapt/\">snaar geknapt, wat nu?</a> en stuur Mike dan een bericht. Met <a href=\"/racket-bespannen-dezelfde-dag/\">service op dezelfde dag</a> (+€5) kan het soms nog dezelfde dag, na bevestiging."],
         ["Houten is a true cycling town, and many players arrive by bike with their racket on their back. Agree a fixed drop-off time and your racket will be ready when you come to collect it.",
          "Broken a string just before a match? Read <a href=\"/en/broken-tennis-string/\">broken string, what now?</a> first and then message Mike. With <a href=\"/en/same-day-racket-stringing/\">same-day service</a> (+€5) it is sometimes possible the same day, after confirmation."],
         [("Welk station ligt het dichtst bij Europaplein?", "Utrecht Vaartsche Rijn ligt dicht bij Europaplein, en Utrecht Centraal (Jaarbeurszijde) ligt op loopafstand. Sprinters vanuit Houten stoppen op beide."),
          ("Wat kost bespannen?", "€27,50 tot €55 per racket, inclusief snaar, arbeid en btw. Service op dezelfde dag kost €5 extra.")],
         [("Which station is closest to Europaplein?", "Utrecht Vaartsche Rijn is close to Europaplein, and Utrecht Centraal (Jaarbeurs side) is within walking distance. Sprinters from Houten stop at both."),
          ("What does stringing cost?", "€27.50 to €55 per racket, including strings, labour and VAT. Same-day service is €5 extra.")]),
    area("maarssen", "Maarssen", "maarssen", "maarssen",
         "Vanaf station Maarssen ben je met de trein in een paar minuten op Utrecht Centraal, en vanaf de Jaarbeurszijde loop je naar Europaplein. Op de fiets rijd je via Zuilen of langs de Vecht in ongeveer een halfuur naar de Jaarbeurs.",
         "From Maarssen station the train takes only a few minutes to Utrecht Centraal, and from the Jaarbeurs side you walk to Europaplein. By bike you ride via Zuilen or along the Vecht to the Jaarbeurs in about half an hour.",
         ["Door de snelle treinverbinding is Europaplein voor spelers uit Maarssen en Maarssenbroek goed bereikbaar, ook als je geen auto hebt. Combineer het met een bezoek aan de stad of met je reis naar je werk.",
          "Speel je met een stugge polyester snaar en merk je dat je arm het voelt? Bespreek met Mike of een multifilament of een <a href=\"/hybride-bespanning/\">hybride bespanning</a> beter past."],
         ["Thanks to the quick train connection, Europaplein is easy to reach for players from Maarssen and Maarssenbroek, even without a car. Combine it with a trip into town or your commute.",
          "Playing with a stiff polyester string and feeling it in your arm? Ask Mike whether a multifilament or a <a href=\"/en/hybrid-stringing/\">hybrid string job</a> would suit you better."],
         [("Hoe lang ben ik onderweg vanuit Maarssen?", "Met de trein een paar minuten naar Utrecht Centraal plus een korte wandeling; met de fiets ongeveer een halfuur."),
          ("Kan Mike een hybride bespanning maken?", "Ja. Mike adviseert je over de combinatie en bevestigt het tarief vooraf.")],
         [("How long is the trip from Maarssen?", "A few minutes by train to Utrecht Centraal plus a short walk; around half an hour by bike."),
          ("Can Mike do a hybrid string job?", "Yes. Mike advises you on the combination and confirms the price in advance.")]),
    area("ijsselstein", "IJsselstein", "ijsselstein", "ijsselstein",
         "Vanuit IJsselstein rijdt de sneltram via Nieuwegein naar Utrecht Centraal; daarna loop je naar de Jaarbeurszijde en Europaplein. Op de fiets ben je ongeveer een halfuur tot drie kwartier onderweg, afhankelijk van je route.",
         "From IJsselstein the tram runs via Nieuwegein to Utrecht Centraal; then you walk to the Jaarbeurs side and Europaplein. By bike it takes roughly 30 to 45 minutes, depending on your route.",
         ["Werk of studeer je in Utrecht? Dan is het vaak het makkelijkst om je racket mee te nemen op een dag dat je toch in de stad bent. Spreek met Mike een brengmoment af dat in je dag past.",
          "Weet je niet welke spanning je nu hebt? Geen probleem. Vertel Mike hoe de bespanning aanvoelt, dan bespreken jullie welke kant je op wilt. Lees ook <a href=\"/welke-spanning-tennisracket/\">welke spanning moet ik kiezen?</a>"],
         ["Do you work or study in Utrecht? Then it is often easiest to bring your racket on a day you are in town anyway. Agree a drop-off time with Mike that fits your day.",
          "Don't know your current tension? No problem. Tell Mike how your strings feel and you will discuss which direction to go. Also read <a href=\"/en/which-string-tension/\">which tension should I choose?</a>"],
         [("Kan ik mijn racket op een vaste dag brengen?", "Ja, in overleg. Spreek een brengmoment af met Mike via WhatsApp."),
          ("Ik weet mijn huidige spanning niet. Is dat erg?", "Nee. Beschrijf hoe je bespanning aanvoelt en wat je wilt veranderen; Mike adviseert je verder.")],
         [("Can I drop off my racket on a set day?", "Yes, by agreement. Arrange a drop-off time with Mike via WhatsApp."),
          ("I don't know my current tension. Is that a problem?", "No. Describe how your strings feel and what you want to change; Mike will advise you.")]),
])

# ---------------------------------------------------------------- strings
# (key, name, gauge, price, kind, nl_blurb, en_blurb, alternatives)
KIND = {
    "syn": ("Synthetische snaar (nylon)", "Synthetic gut (nylon)"),
    "poly": ("Polyester (co-poly)", "Polyester (co-poly)"),
    "multi": ("Multifilament", "Multifilament"),
}
STRING_DATA = [
    ("pros-pro-synthetic", "Pro’s Pro Synthetic", "1,30", "27,50", "syn",
     "De voordeligste snaar in het assortiment: een degelijke synthetische snaar met een neutraal, prettig gevoel. Een goede keuze voor recreatieve spelers, beginners en juniors die niet vaak een snaar breken.",
     "The most affordable string in the range: a solid synthetic gut with a neutral, pleasant feel. A good choice for recreational players, beginners and juniors who rarely break strings.",
     ["tecnifibre-synthetic-gut", "babolat-synthetic-gut", "pros-pro-tec-1000"]),
    ("tecnifibre-synthetic-gut", "Tecnifibre Synthetic Gut", "1,25", "30,00", "syn",
     "Een allround synthetische snaar van Tecnifibre, iets dunner dan de standaard. Dat geeft wat meer gevoel en balcontact, met de betaalbaarheid van een synthetische snaar.",
     "An all-round synthetic gut from Tecnifibre, slightly thinner than standard. That gives a bit more feel and ball bite, at the affordable price of a synthetic string.",
     ["pros-pro-synthetic", "babolat-synthetic-gut", "head-rip-control"]),
    ("babolat-synthetic-gut", "Babolat Synthetic Gut", "1,30", "30,00", "syn",
     "Een bekende allrounder: een synthetische snaar die vergevingsgezind aanvoelt en zijn werk doet voor de meeste clubspelers. Fijn als je een vertrouwde, eenvoudige keuze wilt.",
     "A well-known all-rounder: a synthetic gut that feels forgiving and does the job for most club players. Good if you want a familiar, simple choice.",
     ["pros-pro-synthetic", "tecnifibre-synthetic-gut", "wilson-sensation"]),
    ("pros-pro-cyber-power", "Pro’s Pro Cyber Power", "1,25", "30,00", "poly",
     "Een ronde co-polyester snaar gericht op power en controle, met goede spanningsbehoud volgens de fabrikant. Een betaalbare instap in polyester voor spelers die hard slaan.",
     "A round co-polyester string aimed at power and control, with good tension stability according to the maker. An affordable step into polyester for players who hit hard.",
     ["pros-pro-strategem-8", "pros-pro-blackout", "tecnifibre-red-code"]),
    ("pros-pro-strategem-8", "Pro’s Pro Strategem 8", "1,25", "30,00", "poly",
     "Een achthoekige (octagonale) co-polyester snaar. De randjes van het profiel helpen de snaar de bal te ‘pakken’, wat spelers met veel topspin waarderen.",
     "An eight-sided (octagonal) co-polyester string. The edges of the profile help the string grip the ball, which players with heavy topspin appreciate.",
     ["pros-pro-cyber-spin", "pros-pro-blackout", "pros-pro-cyber-power"]),
    ("pros-pro-cyber-spin", "Pro’s Pro Cyber Spin", "1,30", "30,00", "poly",
     "Een polyester snaar opgebouwd uit vijf in elkaar gedraaide co-polyester strengen. Het getextureerde oppervlak is gemaakt voor grip op de bal en spin.",
     "A polyester string built from five twisted co-polyester strands. The textured surface is designed for grip on the ball and spin.",
     ["pros-pro-strategem-8", "pros-pro-blackout", "tecnifibre-red-code"]),
    ("pros-pro-blackout", "Pro’s Pro Blackout", "1,28", "30,00", "poly",
     "Een vijfhoekige (pentagonale) co-polyester snaar voor spin en controle. Een stevige, duurzame keuze voor spelers die vaak snaren breken.",
     "A five-sided (pentagonal) co-polyester string for spin and control. A firm, durable choice for players who break strings often.",
     ["pros-pro-strategem-8", "pros-pro-cyber-spin", "tecnifibre-red-code"]),
    ("tecnifibre-red-code", "Tecnifibre Red Code", "1,20", "35,00", "poly",
     "Een dunne co-polyester snaar van Tecnifibre. Door de dikte van 1,20 mm voelt hij directer aan en geeft hij veel balcontact, met de controle die je van polyester verwacht.",
     "A thin co-polyester string from Tecnifibre. At 1.20 mm it feels more direct and gives plenty of ball bite, with the control you expect from polyester.",
     ["pros-pro-cyber-power", "pros-pro-strategem-8", "head-rip-control"]),
    ("pros-pro-tec-1000", "Pro’s Pro Tec 1000", "1,31", "35,00", "multi",
     "Een multifilament snaar opgebouwd uit microvezels. Gemaakt voor comfort en power, en een logische stap omhoog als je een synthetische snaar te hard vindt aanvoelen.",
     "A multifilament string made of micro-fibres. Built for comfort and power, and a logical step up if a synthetic gut feels too harsh.",
     ["wilson-sensation", "tecnifibre-xr3", "pros-pro-synthetic"]),
    ("wilson-sensation", "Wilson Sensation", "1,35", "35,00", "multi",
     "Een klassieke multifilament snaar van Wilson die bekendstaat om zijn zachte, comfortabele gevoel. Veel gekozen door spelers met gevoelige armen.",
     "A classic multifilament string from Wilson known for its soft, comfortable feel. A popular choice for players with sensitive arms.",
     ["pros-pro-tec-1000", "tecnifibre-xr3", "tecnifibre-x-one-biphase"]),
    ("head-rip-control", "Head RIP Control", "1,20", "35,00", "syn",
     "Een synthetische snaar met een kern en omwikkelingen, gericht op controle. In 1,20 mm voelt hij scherp en direct aan zonder de stugheid van polyester.",
     "A synthetic string with a core and outer wraps, aimed at control. At 1.20 mm it feels crisp and direct without the stiffness of polyester.",
     ["tecnifibre-synthetic-gut", "tecnifibre-red-code", "tecnifibre-duramix"]),
    ("tecnifibre-duramix", "Tecnifibre Duramix", "1,35", "45,00", "syn",
     "Een duurzame synthetische snaar van Tecnifibre in een dikke 1,35 mm. Bedoeld voor spelers die een comfortabeler alternatief zoeken voor polyester, maar wel een snaar willen die lang meegaat.",
     "A durable synthetic string from Tecnifibre in a thick 1.35 mm. Meant for players who want a more comfortable alternative to polyester that still lasts.",
     ["head-rip-control", "tecnifibre-xr3", "wilson-sensation"]),
    ("tecnifibre-xr3", "Tecnifibre XR3", "1,25", "50,00", "multi",
     "Een premium multifilament snaar van Tecnifibre met een zacht, levendig gevoel en veel comfort. Een sterke keuze voor spelers die gevoel en armvriendelijkheid voorop zetten.",
     "A premium multifilament string from Tecnifibre with a soft, lively feel and lots of comfort. A strong choice for players who put feel and arm-friendliness first.",
     ["tecnifibre-x-one-biphase", "wilson-sensation", "pros-pro-tec-1000"]),
    ("tecnifibre-x-one-biphase", "Tecnifibre X-One Biphase", "1,24", "55,00", "multi",
     "De topper van het assortiment: een van de bekendste premium multifilament snaren. Veel power, comfort en gevoel, het dichtst bij het gevoel van natuurdarm.",
     "The top of the range: one of the best-known premium multifilament strings. Lots of power, comfort and feel, the closest to the feel of natural gut.",
     ["tecnifibre-xr3", "wilson-sensation", "pros-pro-tec-1000"]),
]
# Tecnifibre TS60 (1,38 · €35) is in the price list but has no page: its specs could not be verified.
KIND_TEXT = {
    "syn": ("Synthetische snaren (nylon) zijn de allrounders: betaalbaar, vergevingsgezind en geschikt voor de meeste recreatieve spelers. Ze verliezen geleidelijk spanning maar blijven redelijk comfortabel.",
            "Synthetic gut (nylon) strings are the all-rounders: affordable, forgiving and suitable for most recreational players. They lose tension gradually but stay reasonably comfortable.",
            "Minder geschikt als je heel vaak snaren breekt door veel topspin; dan gaat een polyester langer mee.",
            "Less suitable if you break strings very often because of heavy topspin; a polyester will last longer."),
    "poly": ("Polyester snaren zijn stug en duurzaam. Ze geven veel controle en helpen bij spin, maar zijn minder comfortabel en verliezen na een tijd hun spanning, ook als ze niet breken.",
             "Polyester strings are stiff and durable. They give lots of control and help with spin, but are less comfortable and lose their tension over time, even if they do not break.",
             "Minder geschikt voor beginners, juniors en spelers met arm- of elleboogklachten. Mike adviseert dan eerder een multifilament of een hybride.",
             "Less suitable for beginners, juniors and players with arm or elbow complaints. Mike will then rather recommend a multifilament or a hybrid."),
    "multi": ("Multifilament snaren bestaan uit honderden fijne vezels. Ze voelen zacht en levendig aan, geven power en zijn het vriendelijkst voor je arm.",
              "Multifilament strings are made of hundreds of fine fibres. They feel soft and lively, give power and are the kindest to your arm.",
              "Minder geschikt als je veel topspin slaat en snel snaren breekt: de vezels slijten dan sneller.",
              "Less suitable if you hit heavy topspin and break strings quickly: the fibres wear faster."),
}
NAME = {s[0]: s[1] for s in STRING_DATA}


def string_page(key, name, gauge, price, kind, bl_nl, bl_en, alts):
    k_nl, k_en = KIND[kind]
    kt = KIND_TEXT[kind]
    gauge_en, price_en = gauge.replace(",", "."), price.replace(",", ".")
    alts_nl = ul(*[f'<a href="/snaren/{a}/">{NAME[a]}</a>' for a in alts])
    alts_en = ul(*[f'<a href="/en/strings/{a}/">{NAME[a]}</a>' for a in alts])
    facts_nl = f'<dl class="facts"><div><dt>Soort</dt><dd>{k_nl}</dd></div><div><dt>Dikte</dt><dd>{gauge} mm</dd></div><div><dt>Prijs per racket</dt><dd>€ {price}</dd></div></dl>'
    facts_en = f'<dl class="facts"><div><dt>Type</dt><dd>{k_en}</dd></div><div><dt>Gauge</dt><dd>{gauge_en} mm</dd></div><div><dt>Price per racket</dt><dd>€{price_en}</dd></div></dl>'
    return {
        "service": True, "parents": ["snaren"],
        "related": ["poly-multi", "hybride", "spanning", "prijs"],
        "nl": {"path": f"/snaren/{key}/", "crumb": name, "kicker": k_nl,
               "title": f"{name} laten bespannen in Utrecht | €{price}",
               "desc": f"Je racket bespannen met {name} ({gauge} mm, {k_nl.lower()}) in Utrecht: €{price} inclusief snaar, arbeid en btw. Voor wie past deze snaar? Advies van Mike.",
               "eyebrow": "SNAAR · " + k_nl.upper(), "h1": f"{name}<br><span>€ {price} per racket.</span>", "h1_plain": name,
               "intro": f"{name} is een {k_nl.lower()} in {gauge} mm. Bij Racketbespannen Utrecht kost een volledige bespanning hiermee €{price}, inclusief snaar, arbeid en btw.",
               "body": "\n".join([
                   "      " + facts_nl,
                   sec("Over deze snaar", bl_nl),
                   sec("Voor wie is het?", kt[0], kt[2]),
                   sec("Spanning", "Er is geen vaste spanning die voor iedereen goed is. Mike kiest de spanning samen met jou, op basis van je racket, je speelstijl en hoe je huidige bespanning aanvoelt. Lees meer over <a href=\"/welke-spanning-tennisracket/\">welke spanning je kiest</a>."),
                   sec("Vergelijkbare snaren", alts_nl),
               ])},
        "en": {"path": f"/en/strings/{key}/", "crumb": name, "kicker": k_en,
               "title": f"{name} racket stringing in Utrecht | €{price_en}",
               "desc": f"Have your racket strung with {name} ({gauge_en} mm, {k_en.lower()}) in Utrecht: €{price_en} including strings, labour and VAT. Who is it for? Advice from Mike.",
               "eyebrow": "STRING · " + k_en.upper(), "h1": f"{name}<br><span>€{price_en} per racket.</span>", "h1_plain": name,
               "intro": f"{name} is a {k_en.lower()} string in {gauge_en} mm. At Racketbespannen Utrecht a full restring with it costs €{price_en}, including strings, labour and VAT.",
               "body": "\n".join([
                   "      " + facts_en,
                   sec("About this string", bl_en),
                   sec("Who is it for?", kt[1], kt[3]),
                   sec("Tension", "There is no single tension that suits everyone. Mike chooses the tension with you, based on your racket, your playing style and how your current strings feel. Read more about <a href=\"/en/which-string-tension/\">choosing a tension</a>."),
                   sec("Similar strings", alts_en),
               ])},
    }


STRINGS = [{"key": "snaar-" + s[0], "page": string_page(*s)} for s in STRING_DATA]

# Full price list (incl. TS60) used on price + strings overview.
PRICE_LIST = [(s[0], s[1], s[2], s[3], s[4]) for s in STRING_DATA]
PRICE_LIST.insert(7, (None, "Tecnifibre TS60", "1,38", "35,00", None))


def price_table(lang):
    rows = []
    for key, name, gauge, price, kind in PRICE_LIST:
        if lang == "en":
            gauge, price = gauge.replace(",", "."), price.replace(",", ".")
        link = name if key is None else (f'<a href="/snaren/{key}/">{name}</a>' if lang == "nl" else f'<a href="/en/strings/{key}/">{name}</a>')
        k = "—" if kind is None else KIND[kind][0 if lang == "nl" else 1]
        rows.append(f'<tr><th scope="row">{link}</th><td>{k}</td><td>{gauge}</td><td>€ {price}</td></tr>' if lang == "nl" else
                    f'<tr><th scope="row">{link}</th><td>{k}</td><td>{gauge}</td><td>€{price}</td></tr>')
    head = ("<tr><th scope=\"col\">Snaar</th><th scope=\"col\">Soort</th><th scope=\"col\">Dikte (mm)</th><th scope=\"col\">Per racket</th></tr>" if lang == "nl"
            else "<tr><th scope=\"col\">String</th><th scope=\"col\">Type</th><th scope=\"col\">Gauge (mm)</th><th scope=\"col\">Per racket</th></tr>")
    cap = "Tarieven voor een volledige bespanning, inclusief snaar, arbeid en btw" if lang == "nl" else "Prices for a full restring, including strings, labour and VAT"
    return f'<div class="price-table-wrap"><table><caption>{cap}</caption><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>'


# ---------------------------------------------------------------- other pages
PAGES = dict(AREAS)

PAGES["prijs"] = {
    "service": True, "related": ["snaren", "dezelfde-dag", "hybride", "hoe-vaak"],
    "nl": {"path": "/wat-kost-racket-bespannen/", "crumb": "Wat kost bespannen?", "kicker": "Tarieven",
           "title": "Wat kost een racket bespannen? Tarieven 2026 | Utrecht",
           "desc": "Wat kost het om je tennisracket te laten bespannen? In Utrecht €27,50 tot €55 per racket, inclusief snaar, arbeid en btw. Alle 15 snaren en prijzen op een rij.",
           "eyebrow": "TARIEVEN · INCLUSIEF SNAAR, ARBEID & BTW", "h1": "Wat kost een racket<br><span>bespannen?</span>", "h1_plain": "Wat kost een racket bespannen?",
           "intro": "Bij Racketbespannen Utrecht betaal je €27,50 tot €55 per racket. Dat is de volledige prijs: snaar, arbeid en btw zitten erin. Hieronder zie je alle snaren en wat je bij het vergelijken moet letten.",
           "body": "\n".join([
               sec("Alle snaren en tarieven", price_table("nl")),
               sec("Extra's", ul("<strong>Service op dezelfde dag:</strong> + €5, na bevestiging door Mike. Zie <a href=\"/racket-bespannen-dezelfde-dag/\">bespannen op dezelfde dag</a>.",
                                 "<strong>Hybride bespanning</strong> (twee snaren): Mike adviseert en bevestigt het tarief vooraf. Zie <a href=\"/hybride-bespanning/\">hybride bespanning</a>.")),
               sec("Waar betaal je eigenlijk voor?",
                   "De prijs van een bespanning bestaat uit twee delen: de snaar zelf en het werk. Een synthetische snaar is goedkoper dan een premium multifilament, terwijl het bespannen zelf ongeveer even veel werk is. Daarom loopt de prijs uiteen van €27,50 tot €55.",
                   "Een bespanning door een tenniscoach betekent ook dat je advies krijgt: Mike kijkt naar je racket, je spel en wat je van je huidige snaar vindt."),
               sec("Vergelijken met een winkel of club",
                   "Let bij het vergelijken van prijzen op wat er inbegrepen is. Sommige aanbieders noemen een tarief voor alleen het bespannen, en rekenen de snaar apart. Andere tarieven zijn exclusief btw. Bij Racketbespannen Utrecht is de prijs altijd per racket, voor een volledige bespanning, inclusief snaar, arbeid en btw.",
                   ul("Is de snaar inbegrepen, of betaal je die apart?", "Is de prijs inclusief btw?", "Wat kost spoed of dezelfde dag?", "Krijg je advies over snaar en spanning?")),
               sec("Welke snaar past bij je budget?",
                   ul("<strong>€27,50 – €30:</strong> synthetische snaren en betaalbare polyesters. Prima voor recreatief spel en voor spelers die vaak breken.",
                      "<strong>€35:</strong> dunnere polyester, comfortabele multifilament en controlesnaren.",
                      "<strong>€45 – €55:</strong> duurzame synthetische snaren en premium multifilament voor maximaal comfort en gevoel."),
                   "Twijfel je? Vraag Mike om advies, dan kiest hij samen met jou een snaar die bij je spel en budget past."),
           ]),
           "faqs": [("Is de snaar inbegrepen in de prijs?", "Ja. Alle tarieven zijn per racket, voor een volledige bespanning, inclusief snaar, arbeid en btw."),
                    ("Wat kost service op dezelfde dag?", "€5 extra bovenop het tarief van de snaar, na bevestiging door Mike."),
                    ("Wat kost een hybride bespanning?", "Dat hangt af van de twee snaren. Mike adviseert je en bevestigt het tarief vooraf.")]},
    "en": {"path": "/en/racket-stringing-price/", "crumb": "Stringing prices", "kicker": "Prices",
           "title": "How much does racket stringing cost? Prices 2026 | Utrecht",
           "desc": "How much does it cost to restring a tennis racket? In Utrecht €27.50 to €55 per racket, including strings, labour and VAT. All 15 strings and prices.",
           "eyebrow": "PRICES · INCLUDING STRINGS, LABOUR & VAT", "h1": "How much does<br><span>stringing cost?</span>", "h1_plain": "How much does racket stringing cost?",
           "intro": "At Racketbespannen Utrecht you pay €27.50 to €55 per racket. That is the full price: strings, labour and VAT are included. Below are all strings and what to look for when comparing.",
           "body": "\n".join([
               sec("All strings and prices", price_table("en")),
               sec("Extras", ul("<strong>Same-day service:</strong> + €5, after confirmation by Mike. See <a href=\"/en/same-day-racket-stringing/\">same-day stringing</a>.",
                                "<strong>Hybrid stringing</strong> (two strings): Mike advises and confirms the price in advance. See <a href=\"/en/hybrid-stringing/\">hybrid stringing</a>.")),
               sec("What are you paying for?",
                   "The price of a string job has two parts: the string itself and the labour. A synthetic gut costs less than a premium multifilament, while the stringing takes roughly the same work. That is why prices range from €27.50 to €55.",
                   "Having a tennis coach string your racket also means advice: Mike looks at your racket, your game and what you think of your current strings."),
               sec("Comparing with a shop or club",
                   "When comparing prices, check what is included. Some providers quote a price for labour only and charge the string separately. Others quote prices excluding VAT. At Racketbespannen Utrecht the price is always per racket, for a full restring, including strings, labour and VAT.",
                   ul("Is the string included, or charged separately?", "Is VAT included?", "What does rush or same-day service cost?", "Do you get advice on strings and tension?")),
               sec("Which string fits your budget?",
                   ul("<strong>€27.50 – €30:</strong> synthetic gut and affordable polyesters. Fine for recreational play and for players who break strings often.",
                      "<strong>€35:</strong> thinner polyester, comfortable multifilament and control strings.",
                      "<strong>€45 – €55:</strong> durable synthetics and premium multifilament for maximum comfort and feel."),
                   "Not sure? Ask Mike for advice and he will choose a string that fits your game and budget."),
           ]),
           "faqs": [("Is the string included in the price?", "Yes. All prices are per racket, for a full restring, including strings, labour and VAT."),
                    ("What does same-day service cost?", "€5 on top of the string price, after confirmation by Mike."),
                    ("What does hybrid stringing cost?", "It depends on the two strings. Mike advises you and confirms the price in advance.")]},
}

PAGES["dezelfde-dag"] = {
    "service": True, "related": ["snaar-geknapt", "prijs", "werkwijze"],
    "nl": {"path": "/racket-bespannen-dezelfde-dag/", "crumb": "Bespannen op dezelfde dag", "kicker": "Spoed",
           "title": "Racket bespannen op dezelfde dag | Spoedservice Utrecht",
           "desc": "Snaar geknapt en morgen een wedstrijd? Laat je tennisracket in Utrecht op dezelfde dag bespannen voor €5 extra, na bevestiging door Mike. Afspraak via WhatsApp.",
           "eyebrow": "SPOEDSERVICE · + €5", "h1": "Racket bespannen<br><span>op dezelfde dag.</span>", "h1_plain": "Racket bespannen op dezelfde dag",
           "intro": "Snaar geknapt vlak voor een wedstrijd of training? Met service op dezelfde dag breng je je racket en haal je hem dezelfde dag weer op. Dit kost €5 extra en kan na bevestiging door Mike.",
           "body": "\n".join([
               sec("Zo werkt het", ol("Stuur Mike een WhatsApp en vermeld dat je service op dezelfde dag wilt. Noem je racket en, als je die weet, je snaar en spanning.",
                                      "Mike laat weten of het die dag lukt en spreekt een brengmoment en een ophaalmoment met je af.",
                                      "Je brengt je racket naar Europaplein 300 in Utrecht en haalt hem op het afgesproken moment weer op.")),
               sec("Wat kost het?", "Het tarief van je snaar (€27,50 tot €55, inclusief snaar, arbeid en btw) plus €5 voor service op dezelfde dag. Bekijk <a href=\"/wat-kost-racket-bespannen/\">alle tarieven</a>."),
               sec("Wanneer lukt het niet?", "Service op dezelfde dag hangt af van Mikes beschikbaarheid. Stuur daarom zo vroeg mogelijk een bericht. Lukt het niet op dezelfde dag, dan is bespannen binnen 24 uur vaak wel mogelijk, in overleg."),
               sec("Tip: houd een tweede racket klaar", "Speel je competitie of toernooien? Met een tweede, gelijk bespannen racket kun je een wedstrijd gewoon uitspelen als er een snaar knapt. Mike kan beide rackets op dezelfde manier bespannen."),
           ]),
           "faqs": [("Hoe laat moet ik mijn bericht sturen?", "Zo vroeg mogelijk op de dag. Mike bevestigt of service op dezelfde dag lukt en wanneer je kunt brengen en ophalen."),
                    ("Is binnen 24 uur ook mogelijk?", "Ja, bespannen binnen 24 uur is mogelijk. Stem de beschikbaarheid vooraf af met Mike."),
                    ("Kan ik ook in het weekend?", "Vraag het Mike via WhatsApp. Brengen en ophalen gaat altijd op afspraak.")]},
    "en": {"path": "/en/same-day-racket-stringing/", "crumb": "Same-day stringing", "kicker": "Rush",
           "title": "Same-day racket stringing | Rush service Utrecht",
           "desc": "Broke a string and have a match tomorrow? Get your tennis racket restrung the same day in Utrecht for €5 extra, after confirmation by Mike. Book via WhatsApp.",
           "eyebrow": "RUSH SERVICE · + €5", "h1": "Same-day<br><span>racket stringing.</span>", "h1_plain": "Same-day racket stringing",
           "intro": "Broke a string just before a match or practice? With same-day service you drop off your racket and collect it the same day. It costs €5 extra and is available after confirmation by Mike.",
           "body": "\n".join([
               sec("How it works", ol("Send Mike a WhatsApp saying you want same-day service. Mention your racket and, if you know them, your strings and tension.",
                                      "Mike tells you whether it is possible that day and agrees a drop-off and collection time with you.",
                                      "You drop off your racket at Europaplein 300 in Utrecht and collect it at the agreed time.")),
               sec("What does it cost?", "The price of your string (€27.50 to €55, including strings, labour and VAT) plus €5 for same-day service. See <a href=\"/en/racket-stringing-price/\">all prices</a>."),
               sec("When is it not possible?", "Same-day service depends on Mike's availability, so send your message as early as possible. If the same day does not work, stringing within 24 hours is often possible by arrangement."),
               sec("Tip: keep a second racket ready", "Playing league matches or tournaments? With a second racket strung the same way you can finish a match if a string breaks. Mike can string both rackets identically."),
           ]),
           "faqs": [("How early should I send my message?", "As early in the day as possible. Mike confirms whether same-day service is possible and when you can drop off and collect."),
                    ("Is within 24 hours also possible?", "Yes, stringing within 24 hours is possible. Agree availability with Mike in advance."),
                    ("Can I come at the weekend?", "Ask Mike via WhatsApp. Drop-off and collection are always by appointment.")]},
}

# strings overview
_groups_nl, _groups_en = [], []
for kind in ("syn", "poly", "multi"):
    items = [s for s in STRING_DATA if s[4] == kind]
    _groups_nl.append(sec(KIND[kind][0], KIND_TEXT[kind][0], ul(*[f'<a href="/snaren/{s[0]}/">{s[1]}</a> · {s[2]} mm · € {s[3]}' for s in items])))
    _groups_en.append(sec(KIND[kind][1], KIND_TEXT[kind][1], ul(*[f'<a href="/en/strings/{s[0]}/">{s[1]}</a> · {s[2].replace(",", ".")} mm · €{s[3].replace(",", ".")}' for s in items])))

PAGES["snaren"] = {
    "related": ["poly-multi", "hybride", "tenniselleboog", "prijs"],
    "nl": {"path": "/snaren/", "crumb": "Snaren", "kicker": "Snaren",
           "title": "Tennissnaren: welke snaar past bij jou? | Racketbespannen Utrecht",
           "desc": "Alle 15 tennissnaren van Racketbespannen Utrecht: synthetisch, polyester en multifilament. Voor wie elke snaar geschikt is, met dikte en prijs inclusief bespannen.",
           "eyebrow": "SNAREN · 15 OPTIES", "h1": "Welke snaar<br><span>past bij jou?</span>", "h1_plain": "Welke snaar past bij jou?",
           "intro": "Mike werkt met 15 snaren, van een betaalbare synthetische snaar tot premium multifilament. Hieronder zie je ze per soort, met voor wie ze geschikt zijn. Je hoeft niet zelf te kiezen: Mike adviseert je graag.",
           "body": "\n".join(_groups_nl + [sec("Nog meer opties", "Ook Tecnifibre TS60 (1,38 mm, € 35) staat in de prijslijst. Vraag Mike of deze snaar bij je past. Een combinatie van twee snaren kan ook: zie <a href=\"/hybride-bespanning/\">hybride bespanning</a>.")])},
    "en": {"path": "/en/strings/", "crumb": "Strings", "kicker": "Strings",
           "title": "Tennis strings: which string suits you? | Racketbespannen Utrecht",
           "desc": "All 15 tennis strings at Racketbespannen Utrecht: synthetic gut, polyester and multifilament. Who each string suits, with gauge and price including stringing.",
           "eyebrow": "STRINGS · 15 OPTIONS", "h1": "Which string<br><span>suits you?</span>", "h1_plain": "Which string suits you?",
           "intro": "Mike works with 15 strings, from an affordable synthetic gut to premium multifilament. Below they are grouped by type, with who each suits. You don't have to choose yourself: Mike is happy to advise.",
           "body": "\n".join(_groups_en + [sec("More options", "Tecnifibre TS60 (1.38 mm, €35) is also on the price list. Ask Mike whether it suits you. A combination of two strings is possible too: see <a href=\"/en/hybrid-stringing/\">hybrid stringing</a>.")])},
}
