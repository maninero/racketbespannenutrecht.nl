"""Guide pages. NL first, EN twin. Trust pages are in content_trust.py."""
from content import sec, ul, ol, placeholder

G = {}

G["hybride"] = {
    "service": True, "related": ["poly-multi", "snaren", "tenniselleboog", "prijs"],
    "nl": {"path": "/hybride-bespanning/", "crumb": "Hybride bespanning", "kicker": "Snaarkeuze",
           "title": "Hybride bespanning: twee snaren in één racket | Utrecht",
           "desc": "Wat is een hybride bespanning en voor wie is het? Combineer polyester en multifilament voor controle én comfort. Mike adviseert en bevestigt het tarief vooraf.",
           "eyebrow": "SNAARKEUZE · HYBRIDE", "h1": "Hybride bespanning:<br><span>het beste van twee.</span>", "h1_plain": "Hybride bespanning",
           "intro": "Bij een hybride bespanning gebruik je een andere snaar voor de lengtesnaren (mains) dan voor de dwarssnaren (crosses). Zo combineer je bijvoorbeeld de controle van polyester met het comfort van multifilament.",
           "body": "\n".join([
               sec("Hoe werkt het?", "Een racket heeft lengtesnaren en dwarssnaren. De lengtesnaren bepalen het meest hoe de bespanning aanvoelt en hoeveel spin je kunt maken. Met een hybride kies je voor elke richting een snaar met andere eigenschappen."),
               sec("Veelgebruikte combinaties", ul(
                   "<strong>Polyester in de lengte, multifilament in de breedte:</strong> controle en duurzaamheid, met een zachter gevoel dan volledig polyester.",
                   "<strong>Multifilament in de lengte, polyester in de breedte:</strong> vooral comfort en power, met iets meer duurzaamheid dan volledig multifilament.",
                   "<strong>Twee polyesters:</strong> bijvoorbeeld een spin-snaar met een rond profiel, voor spelers die veel breken.")),
               sec("Voor wie is een hybride?", "Een hybride past goed als je de controle van polyester wilt, maar volledig polyester te stug vindt voor je arm. Ook spelers die een dure multifilament te snel kapot slaan, kunnen met een hybride langer doen met hun bespanning."),
               sec("Wat kost het?", "Dat hangt af van de twee snaren die je kiest. Mike adviseert je over de combinatie en bevestigt het tarief vooraf. Bekijk de <a href=\"/snaren/\">snaren</a> en <a href=\"/wat-kost-racket-bespannen/\">tarieven</a>."),
           ]),
           "faqs": [("Kost een hybride bespanning meer?", "Het tarief hangt af van de twee snaren. Mike bevestigt de prijs vooraf, zodat je niet voor verrassingen komt te staan."),
                    ("Welke snaar komt in de lengte?", "Meestal de snaar die het meeste bepaalt hoe je wilt dat het voelt, vaak de polyester voor controle. Mike adviseert op basis van je spel.")]},
    "en": {"path": "/en/hybrid-stringing/", "crumb": "Hybrid stringing", "kicker": "Choosing strings",
           "title": "Hybrid stringing: two strings in one racket | Utrecht",
           "desc": "What is hybrid stringing and who is it for? Combine polyester and multifilament for control and comfort. Mike advises and confirms the price in advance.",
           "eyebrow": "CHOOSING STRINGS · HYBRID", "h1": "Hybrid stringing:<br><span>the best of both.</span>", "h1_plain": "Hybrid stringing",
           "intro": "With a hybrid you use a different string for the mains than for the crosses. That way you combine, for example, the control of polyester with the comfort of multifilament.",
           "body": "\n".join([
               sec("How does it work?", "A racket has main strings (vertical) and cross strings (horizontal). The mains largely determine how the string bed feels and how much spin you can generate. With a hybrid you choose a string with different properties for each direction."),
               sec("Common combinations", ul(
                   "<strong>Polyester mains, multifilament crosses:</strong> control and durability, with a softer feel than full polyester.",
                   "<strong>Multifilament mains, polyester crosses:</strong> mostly comfort and power, with a bit more durability than full multifilament.",
                   "<strong>Two polyesters:</strong> for example a shaped spin string with a round one, for players who break a lot.")),
               sec("Who is a hybrid for?", "A hybrid works well if you want the control of polyester but find full polyester too stiff for your arm. Players who break an expensive multifilament too quickly can also make a string job last longer with a hybrid."),
               sec("What does it cost?", "It depends on the two strings you choose. Mike advises you on the combination and confirms the price in advance. See the <a href=\"/en/strings/\">strings</a> and <a href=\"/en/racket-stringing-price/\">prices</a>."),
           ]),
           "faqs": [("Does a hybrid cost more?", "The price depends on the two strings. Mike confirms it in advance, so there are no surprises."),
                    ("Which string goes in the mains?", "Usually the string that matters most for the feel you want, often the polyester for control. Mike advises based on your game.")]},
}

G["poly-multi"] = {
    "related": ["hybride", "tenniselleboog", "snaren", "spanning"],
    "nl": {"path": "/polyester-of-multifilament/", "crumb": "Polyester of multifilament", "kicker": "Snaarkeuze",
           "title": "Polyester of multifilament snaar? Het verschil uitgelegd",
           "desc": "Polyester of multifilament tennissnaar: wat is het verschil in controle, spin, comfort en duurzaamheid? En welke past bij jouw spel? Uitleg van KNLTB-coach Mike.",
           "eyebrow": "SNAARKEUZE · POLY VS MULTI", "h1": "Polyester of<br><span>multifilament?</span>", "h1_plain": "Polyester of multifilament?",
           "intro": "De twee grootste groepen tennissnaren voelen heel verschillend aan. Polyester is stug en geeft controle; multifilament is zacht en comfortabel. Welke past bij jou hangt af van hoe je speelt.",
           "body": "\n".join([
               sec("Het verschil in het kort", '<div class="price-table-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Polyester</th><th scope="col">Multifilament</th></tr></thead><tbody>'
                   '<tr><th scope="row">Gevoel</th><td>Stug, direct</td><td>Zacht, levendig</td></tr>'
                   '<tr><th scope="row">Controle</th><td>Veel</td><td>Gemiddeld</td></tr>'
                   '<tr><th scope="row">Power</th><td>Minder</td><td>Meer</td></tr>'
                   '<tr><th scope="row">Spin</th><td>Helpt</td><td>Minder</td></tr>'
                   '<tr><th scope="row">Comfort voor je arm</th><td>Minder</td><td>Veel</td></tr>'
                   '<tr><th scope="row">Duurzaamheid</th><td>Breekt minder snel, maar verliest spanning</td><td>Slijt sneller bij veel topspin</td></tr>'
                   '</tbody></table></div>'),
               sec("Kies polyester als…", ul("je hard slaat met veel topspin;", "je vaak snaren breekt;", "je de bal te ver slaat met een zachte snaar.")),
               sec("Kies multifilament als…", ul("je comfort belangrijk vindt of last hebt van je arm;", "je wat meer power uit je racket wilt halen;", "je een beginnende of recreatieve speler bent.")),
               sec("Twijfel je?", "Dan is een synthetische snaar een goede middenweg, of een <a href=\"/hybride-bespanning/\">hybride</a>: polyester in de lengte en multifilament in de breedte. Bekijk alle <a href=\"/snaren/\">snaren</a> of vraag Mike om advies."),
           ]),
           "faqs": [("Is polyester slecht voor je arm?", "Polyester is stugger dan multifilament en kan bij gevoelige spelers armklachten verergeren. Heb je klachten, lees dan <a href=\"/snaren-tenniselleboog/\">snaren bij een tenniselleboog</a>."),
                    ("Waarom verliest polyester spanning?", "Polyester rekt na het bespannen langzaam uit. De snaar breekt niet, maar voelt na een tijd ‘dood’ aan. Daarom is het verstandig polyester regelmatig te vervangen.")]},
    "en": {"path": "/en/polyester-vs-multifilament/", "crumb": "Polyester vs multifilament", "kicker": "Choosing strings",
           "title": "Polyester or multifilament string? The difference explained",
           "desc": "Polyester or multifilament tennis string: how do they differ in control, spin, comfort and durability? And which suits your game? Explained by KNLTB coach Mike.",
           "eyebrow": "CHOOSING STRINGS · POLY VS MULTI", "h1": "Polyester or<br><span>multifilament?</span>", "h1_plain": "Polyester or multifilament?",
           "intro": "The two biggest groups of tennis strings feel very different. Polyester is stiff and gives control; multifilament is soft and comfortable. Which suits you depends on how you play.",
           "body": "\n".join([
               sec("The difference in short", '<div class="price-table-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Polyester</th><th scope="col">Multifilament</th></tr></thead><tbody>'
                   '<tr><th scope="row">Feel</th><td>Stiff, direct</td><td>Soft, lively</td></tr>'
                   '<tr><th scope="row">Control</th><td>High</td><td>Medium</td></tr>'
                   '<tr><th scope="row">Power</th><td>Lower</td><td>Higher</td></tr>'
                   '<tr><th scope="row">Spin</th><td>Helps</td><td>Less</td></tr>'
                   '<tr><th scope="row">Arm comfort</th><td>Lower</td><td>High</td></tr>'
                   '<tr><th scope="row">Durability</th><td>Breaks less, but loses tension</td><td>Wears faster with heavy topspin</td></tr>'
                   '</tbody></table></div>'),
               sec("Choose polyester if…", ul("you hit hard with lots of topspin;", "you break strings often;", "the ball flies long with a soft string.")),
               sec("Choose multifilament if…", ul("comfort matters to you or your arm hurts;", "you want a bit more power from your racket;", "you are a beginner or recreational player.")),
               sec("Not sure?", "A synthetic gut is a good middle ground, or try a <a href=\"/en/hybrid-stringing/\">hybrid</a>: polyester mains with multifilament crosses. See all <a href=\"/en/strings/\">strings</a> or ask Mike for advice."),
           ]),
           "faqs": [("Is polyester bad for your arm?", "Polyester is stiffer than multifilament and can make arm complaints worse for sensitive players. If you have complaints, read <a href=\"/en/strings-for-tennis-elbow/\">strings for tennis elbow</a>."),
                    ("Why does polyester lose tension?", "Polyester slowly stretches after stringing. It does not break, but after a while it feels ‘dead’. That is why it is wise to replace polyester regularly.")]},
}

G["tenniselleboog"] = {
    "related": ["poly-multi", "spanning", "snaren", "hybride"],
    "nl": {"path": "/snaren-tenniselleboog/", "crumb": "Snaren bij tenniselleboog", "kicker": "Comfort",
           "title": "Welke snaar bij een tenniselleboog? Armvriendelijk bespannen",
           "desc": "Last van een tenniselleboog of pijnlijke arm? Kies een armvriendelijke snaar en spanning. Waarom multifilament helpt en polyester vaak niet. Advies van Mike in Utrecht.",
           "eyebrow": "COMFORT · ARMVRIENDELIJK", "h1": "Snaren bij een<br><span>tenniselleboog.</span>", "h1_plain": "Snaren bij een tenniselleboog",
           "intro": "Een bespanning lost een tenniselleboog niet op, maar de verkeerde snaar kan klachten wel erger maken. Met een zachtere snaar en de juiste spanning komt er minder schok bij je arm terecht.",
           "body": "\n".join([
               sec("Wat helpt?", ul(
                   "<strong>Een zachte snaar:</strong> multifilament is het meest armvriendelijk. Kijk bijvoorbeeld naar <a href=\"/snaren/wilson-sensation/\">Wilson Sensation</a>, <a href=\"/snaren/tecnifibre-xr3/\">Tecnifibre XR3</a> of <a href=\"/snaren/tecnifibre-x-one-biphase/\">Tecnifibre X-One Biphase</a>.",
                   "<strong>Een iets lagere spanning:</strong> een lagere spanning maakt het snaarbed soepeler. Mike bespreekt met je hoeveel lager zinvol is.",
                   "<strong>Een verse bespanning:</strong> een oude polyester die zijn spanning kwijt is, wordt stug en ‘dood’. Op tijd vervangen helpt.")),
               sec("Wat kun je beter vermijden?", "Volledig polyester is stug en geeft meer schok door aan je arm. Speel je toch graag met polyester, overweeg dan een <a href=\"/hybride-bespanning/\">hybride</a> met multifilament in de breedte, of een dunnere, zachtere polyester."),
               sec("Belangrijk", "Mike is tenniscoach, geen arts of fysiotherapeut. Heb je aanhoudende pijn, laat je dan onderzoeken. Een andere snaar is een aanvulling, geen behandeling."),
           ]),
           "faqs": [("Welke snaar is het beste bij een tenniselleboog?", "Een multifilament snaar is meestal de meest armvriendelijke keuze. Mike adviseert welke het beste past bij je racket en spel."),
                    ("Moet ik lager gaan bespannen?", "Een iets lagere spanning maakt het snaarbed zachter. Hoeveel lager zinvol is, bespreek je met Mike.")]},
    "en": {"path": "/en/strings-for-tennis-elbow/", "crumb": "Strings for tennis elbow", "kicker": "Comfort",
           "title": "Which string for tennis elbow? Arm-friendly stringing",
           "desc": "Suffering from tennis elbow or a sore arm? Choose an arm-friendly string and tension. Why multifilament helps and polyester often doesn't. Advice from Mike in Utrecht.",
           "eyebrow": "COMFORT · ARM-FRIENDLY", "h1": "Strings for<br><span>tennis elbow.</span>", "h1_plain": "Strings for tennis elbow",
           "intro": "Strings won't cure tennis elbow, but the wrong string can make it worse. With a softer string and the right tension, less shock reaches your arm.",
           "body": "\n".join([
               sec("What helps?", ul(
                   "<strong>A soft string:</strong> multifilament is the most arm-friendly. Look at <a href=\"/en/strings/wilson-sensation/\">Wilson Sensation</a>, <a href=\"/en/strings/tecnifibre-xr3/\">Tecnifibre XR3</a> or <a href=\"/en/strings/tecnifibre-x-one-biphase/\">Tecnifibre X-One Biphase</a>.",
                   "<strong>A slightly lower tension:</strong> a lower tension makes the string bed softer. Mike discusses with you how much lower makes sense.",
                   "<strong>Fresh strings:</strong> an old polyester that has lost its tension becomes stiff and ‘dead’. Replacing it in time helps.")),
               sec("What to avoid?", "Full polyester is stiff and passes more shock to your arm. If you still like polyester, consider a <a href=\"/en/hybrid-stringing/\">hybrid</a> with multifilament crosses, or a thinner, softer polyester."),
               sec("Important", "Mike is a tennis coach, not a doctor or physiotherapist. If you have persistent pain, get it checked. A different string is a supplement, not a treatment."),
           ]),
           "faqs": [("Which string is best for tennis elbow?", "A multifilament string is usually the most arm-friendly choice. Mike advises which suits your racket and game best."),
                    ("Should I string at a lower tension?", "A slightly lower tension makes the string bed softer. Discuss with Mike how much lower makes sense.")]},
}

G["hoe-vaak"] = {
    "related": ["snaar-geknapt", "spanning", "poly-multi", "prijs"],
    "nl": {"path": "/hoe-vaak-racket-bespannen/", "crumb": "Hoe vaak bespannen?", "kicker": "Gids",
           "title": "Hoe vaak moet je je tennisracket laten bespannen?",
           "desc": "Hoe vaak moet je je racket laten bespannen? De vuistregel, waarom polyester eerder moet, en de signalen dat je snaar aan vervanging toe is. Uitleg van KNLTB-coach Mike.",
           "eyebrow": "GIDS · ONDERHOUD", "h1": "Hoe vaak moet je<br><span>je racket bespannen?</span>", "h1_plain": "Hoe vaak moet je je racket laten bespannen?",
           "intro": "Ook als er geen snaar knapt, gaat een bespanning achteruit. De snaar verliest spanning en speelt minder goed. Hoe vaak je opnieuw moet bespannen hangt af van hoe vaak en hoe je speelt.",
           "body": "\n".join([
               sec("De vuistregel", "Een veelgebruikte vuistregel is: laat je racket per jaar zo vaak bespannen als je per week speelt. Speel je twee keer per week, dan is twee keer per jaar een goed uitgangspunt. Het is een richtlijn, geen wet."),
               sec("Polyester: eerder vervangen", "Polyester snaren breken minder snel, maar verliezen wel hun spanning. Na een aantal weken intensief spelen voelt de snaar vaak ‘dood’ aan en wordt hij stugger voor je arm. Speel je met polyester, dan is vaker vervangen verstandig, ook zonder gebroken snaar."),
               sec("Signalen dat het tijd is", ul("Een gebroken snaar (natuurlijk).", "De snaren verschuiven en gaan niet meer vanzelf terug.", "De bal vliegt verder of minder gecontroleerd dan je gewend bent.", "Het voelt ‘dood’ of juist hard aan.", "Je voelt het meer in je arm dan vroeger.")),
               sec("Bespreek het met Mike", "Hoe je speelt en hoe vaak je op de baan staat, helpen bij het kiezen van de juiste snaar. Met een duurzamere snaar hoef je minder vaak; met een comfortabelere snaar speel je prettiger. Bekijk de <a href=\"/snaren/\">snaren</a> of vraag om advies."),
           ]),
           "faqs": [("Moet ik opnieuw bespannen als er niets kapot is?", "Vaak wel. Een snaar verliest na verloop van tijd spanning en speelt dan minder goed. Vooral bij polyester merk je dat."),
                    ("Hoe vaak bespannen als ik één keer per week speel?", "Volgens de vuistregel ongeveer één keer per jaar, of eerder als je met polyester speelt of als de snaar ‘dood’ aanvoelt.")]},
    "en": {"path": "/en/how-often-restring-racket/", "crumb": "How often to restring", "kicker": "Guide",
           "title": "How often should you restring your tennis racket?",
           "desc": "How often should you restring your racket? The rule of thumb, why polyester needs replacing sooner, and signs your strings need replacing. Explained by KNLTB coach Mike.",
           "eyebrow": "GUIDE · MAINTENANCE", "h1": "How often should you<br><span>restring your racket?</span>", "h1_plain": "How often should you restring your racket?",
           "intro": "Even if no string breaks, strings deteriorate. They lose tension and play worse. How often you should restring depends on how often and how you play.",
           "body": "\n".join([
               sec("The rule of thumb", "A common rule of thumb: restring as many times a year as you play per week. If you play twice a week, twice a year is a good starting point. It is a guideline, not a law."),
               sec("Polyester: replace sooner", "Polyester strings break less easily but do lose their tension. After a number of weeks of intensive play the string often feels ‘dead’ and becomes harsher on your arm. If you play with polyester, replacing it more often is wise, even without a broken string."),
               sec("Signs it is time", ul("A broken string (of course).", "Strings move and don't slide back by themselves.", "The ball flies further or less controlled than usual.", "It feels ‘dead’ or harsh.", "You feel it in your arm more than before.")),
               sec("Discuss it with Mike", "How you play and how often you are on court help choose the right string. A more durable string means restringing less often; a more comfortable one means nicer play. See the <a href=\"/en/strings/\">strings</a> or ask for advice."),
           ]),
           "faqs": [("Should I restring if nothing is broken?", "Often, yes. A string loses tension over time and plays worse. You notice this especially with polyester."),
                    ("How often if I play once a week?", "By the rule of thumb about once a year, or sooner if you play with polyester or the strings feel ‘dead’.")]},
}

G["spanning"] = {
    "related": ["hoe-vaak", "poly-multi", "tenniselleboog", "beginners"],
    "nl": {"path": "/welke-spanning-tennisracket/", "crumb": "Welke spanning (kg)?", "kicker": "Gids",
           "title": "Welke spanning (kg) moet ik kiezen voor mijn tennisracket?",
           "desc": "Welke spanning kies je voor je tennisracket? Wat lagere en hogere kilo's doen, waar je de aanbevolen range vindt en waarom polyester vaak lager wordt bespannen.",
           "eyebrow": "GIDS · SPANNING", "h1": "Welke spanning<br><span>moet ik kiezen?</span>", "h1_plain": "Welke spanning (kg) moet ik kiezen?",
           "intro": "Er is geen standaard aantal kilo's dat voor iedere speler goed is. De juiste spanning hangt af van je racket, je snaar en hoe je speelt. Wel kun je een paar vaste principes gebruiken.",
           "body": "\n".join([
               sec("Lager of hoger: wat doet het?", ul("<strong>Lagere spanning:</strong> meer power en comfort, de bal springt makkelijker van het snaarbed. Iets minder controle.",
                                                         "<strong>Hogere spanning:</strong> meer controle en een directer gevoel, maar minder power en een stugger snaarbed.")),
               sec("Begin bij je racket", "Op de meeste rackets staat een aanbevolen spanningsbereik, vaak aan de binnenkant van de hals of op het frame. Dat is een goed vertrekpunt. Weet je je huidige spanning, neem die dan mee in je bericht aan Mike."),
               sec("Snaar maakt uit", "Polyester is stugger dan multifilament en wordt daarom vaak wat lager bespannen dan een zachte snaar. Wissel je van snaarsoort, dan is het verstandig ook de spanning te bespreken."),
               sec("Kleine stappen", "Wil je iets veranderen, pas de spanning dan in kleine stappen aan. Zo merk je wat het verschil doet zonder dat je racket ineens heel anders aanvoelt."),
               sec("Laat het advies aan Mike", "Je hoeft zelf geen aantal kilo's te kiezen. Vertel Mike hoe je huidige bespanning aanvoelt en wat je wilt veranderen, dan bespreken jullie samen de spanning."),
           ]),
           "faqs": [("Wat is een normale spanning voor een tennisracket?", "Dat verschilt per racket en snaar. Het aanbevolen bereik op je racket is een goed vertrekpunt; Mike stemt het verder af op je spel."),
                    ("Wordt mijn bal te lang met een lage spanning?", "Een lagere spanning geeft meer power, dus de bal kan verder vliegen. Speel je te lang, dan kan een iets hogere spanning of een andere snaar helpen.")]},
    "en": {"path": "/en/which-string-tension/", "crumb": "Which tension (kg)?", "kicker": "Guide",
           "title": "Which string tension (kg) should I choose for my tennis racket?",
           "desc": "Which tension should you choose for your tennis racket? What lower and higher kilos do, where to find the recommended range and why polyester is often strung lower.",
           "eyebrow": "GUIDE · TENSION", "h1": "Which tension<br><span>should I choose?</span>", "h1_plain": "Which string tension should I choose?",
           "intro": "There is no standard number of kilos that suits every player. The right tension depends on your racket, your string and how you play. But a few principles help.",
           "body": "\n".join([
               sec("Lower or higher: what does it do?", ul("<strong>Lower tension:</strong> more power and comfort, the ball comes off the string bed more easily. Slightly less control.",
                                                            "<strong>Higher tension:</strong> more control and a more direct feel, but less power and a stiffer string bed.")),
               sec("Start with your racket", "Most rackets show a recommended tension range, often on the inside of the throat or on the frame. That is a good starting point. If you know your current tension, include it in your message to Mike."),
               sec("The string matters", "Polyester is stiffer than multifilament and is therefore often strung somewhat lower than a soft string. If you change string type, it is wise to discuss tension too."),
               sec("Small steps", "If you want to change something, adjust tension in small steps. That way you notice the difference without your racket suddenly feeling completely different."),
               sec("Leave the advice to Mike", "You don't need to pick a number of kilos yourself. Tell Mike how your current strings feel and what you want to change, and you'll decide on tension together."),
           ]),
           "faqs": [("What is a normal tension for a tennis racket?", "It varies by racket and string. The recommended range on your racket is a good starting point; Mike fine-tunes it to your game."),
                    ("Will my shots go long with low tension?", "Lower tension gives more power, so the ball can fly further. If you hit long, a slightly higher tension or a different string can help.")]},
}

G["snaar-geknapt"] = {
    "related": ["dezelfde-dag", "hoe-vaak", "poly-multi"],
    "nl": {"path": "/snaar-geknapt/", "crumb": "Snaar geknapt", "kicker": "Gids",
           "title": "Snaar geknapt, wat nu? Zo snel weer spelen | Utrecht",
           "desc": "Tennissnaar geknapt? Dit doe je meteen, waarom je niet met een kapotte snaar door moet spelen en hoe je je racket in Utrecht snel opnieuw laat bespannen.",
           "eyebrow": "GIDS · SNAAR GEKNAPT", "h1": "Snaar geknapt?<br><span>Dit doe je nu.</span>", "h1_plain": "Snaar geknapt, wat nu?",
           "intro": "Een geknapte snaar overkomt iedereen die regelmatig speelt. Met deze stappen ben je snel weer op de baan.",
           "body": "\n".join([
               sec("Wat je meteen doet", ol(
                   "<strong>Stop met spelen met dat racket.</strong> Met een kapotte snaar verdeelt de spanning zich ongelijk over het frame, en de bal gedraagt zich onvoorspelbaar.",
                   "<strong>Knip de overige snaren door</strong> als je het racket een tijd niet laat bespannen. Begin in het midden en werk naar buiten, zodat de spanning gelijkmatig van het frame gaat. Twijfel je, laat het dan zo en neem het racket mee naar Mike.",
                   "<strong>Noteer wat je weet:</strong> merk en model van je racket en, als je die weet, de snaar en spanning.",
                   "<strong>Stuur Mike een WhatsApp</strong> met die gegevens en wanneer je je racket weer nodig hebt.")),
               sec("Snel nodig?", "Bespannen binnen 24 uur is mogelijk in overleg. Heb je hem dezelfde dag nodig, vraag dan naar <a href=\"/racket-bespannen-dezelfde-dag/\">service op dezelfde dag</a> (+€5), na bevestiging door Mike."),
               sec("Breek je vaak snaren?", "Breek je regelmatig, dan is een duurzamere snaar of een andere spanning het overwegen waard. Polyester gaat bij spelers met veel topspin meestal langer mee. Lees <a href=\"/polyester-of-multifilament/\">polyester of multifilament</a>."),
           ]),
           "faqs": [("Kan ik doorspelen met een geknapte snaar?", "Liever niet. De spanning op het frame wordt ongelijk en het balgevoel klopt niet meer. Laat je racket zo snel mogelijk opnieuw bespannen."),
                    ("Kan alleen de kapotte snaar vervangen worden?", "Meestal wordt het hele racket opnieuw bespannen, zodat de spanning overal gelijk is. De tarieven gelden voor een volledige bespanning.")]},
    "en": {"path": "/en/broken-tennis-string/", "crumb": "Broken string", "kicker": "Guide",
           "title": "Broken tennis string, what now? Back on court fast | Utrecht",
           "desc": "Broke a tennis string? What to do right away, why you shouldn't keep playing with a broken string and how to get your racket restrung quickly in Utrecht.",
           "eyebrow": "GUIDE · BROKEN STRING", "h1": "Broken a string?<br><span>Do this now.</span>", "h1_plain": "Broken string, what now?",
           "intro": "A broken string happens to everyone who plays regularly. With these steps you will be back on court quickly.",
           "body": "\n".join([
               sec("What to do right away", ol(
                   "<strong>Stop playing with that racket.</strong> With a broken string, tension is spread unevenly over the frame and the ball behaves unpredictably.",
                   "<strong>Cut out the remaining strings</strong> if the racket won't be restrung for a while. Start in the middle and work outwards so tension leaves the frame evenly. If in doubt, leave it and bring it to Mike as it is.",
                   "<strong>Note what you know:</strong> your racket's brand and model and, if you know them, the string and tension.",
                   "<strong>Send Mike a WhatsApp</strong> with those details and when you need your racket back.")),
               sec("Need it fast?", "Stringing within 24 hours is possible by arrangement. If you need it the same day, ask for <a href=\"/en/same-day-racket-stringing/\">same-day service</a> (+€5), after confirmation by Mike."),
               sec("Breaking strings often?", "If you break strings regularly, a more durable string or different tension is worth considering. For players with heavy topspin, polyester usually lasts longer. Read <a href=\"/en/polyester-vs-multifilament/\">polyester vs multifilament</a>."),
           ]),
           "faqs": [("Can I keep playing with a broken string?", "Better not. Tension on the frame becomes uneven and the feel is off. Have your racket restrung as soon as possible."),
                    ("Can just the broken string be replaced?", "Usually the whole racket is restrung so tension is even everywhere. Prices are for a full restring.")]},
}

G["beginners"] = {
    "related": ["spanning", "hoe-vaak", "snaren", "prijs"],
    "nl": {"path": "/racket-bespannen-beginners-junioren/", "crumb": "Beginners en junioren", "kicker": "Gids",
           "title": "Racket bespannen voor beginners en junioren | Utrecht",
           "desc": "Welke snaar en spanning past bij een beginner of junior? Waarom een zachte, betaalbare snaar vaak de beste keuze is. Advies van KNLTB-tenniscoach Mike in Utrecht.",
           "eyebrow": "GIDS · BEGINNERS & JUNIOREN", "h1": "Bespannen voor<br><span>beginners en junioren.</span>", "h1_plain": "Racket bespannen voor beginners en junioren",
           "intro": "Wie net begint, of een kind dat tennis leert, heeft vooral baat bij een bespanning die vergevingsgezind en comfortabel is. Een dure profsnaar is dan meestal niet nodig.",
           "body": "\n".join([
               sec("Kies een zachte snaar", "Een synthetische snaar of multifilament is prettig voor je arm en geeft makkelijk power, zodat de bal zonder veel kracht over het net gaat. Goede, betaalbare keuzes zijn <a href=\"/snaren/pros-pro-synthetic/\">Pro’s Pro Synthetic</a> (€27,50) en <a href=\"/snaren/babolat-synthetic-gut/\">Babolat Synthetic Gut</a> (€30)."),
               sec("Vermijd polyester", "Polyester is stug en gemaakt voor spelers die hard slaan met veel spin. Voor beginners en juniors is het meestal te hard en minder comfortabel voor de arm."),
               sec("Spanning", "Een niet te hoge spanning geeft meer power en comfort. Juniorrackets zijn kleiner en lichter; Mike stemt de spanning af op het racket en de speler."),
               sec("Een coach die meedenkt", "Mike is KNLTB-tenniscoach en ziet dagelijks spelers van elk niveau. Hij helpt je kiezen wat past bij waar jij of je kind nu staat, zonder te veel uit te geven."),
           ]),
           "faqs": [("Moet een juniorracket opnieuw bespannen worden?", "Ja, ook juniorrackets. Vooral als er een snaar knapt of als de bespanning slap aanvoelt."),
                    ("Wat is de goedkoopste optie?", "Pro’s Pro Synthetic voor €27,50 per racket, inclusief snaar, arbeid en btw.")]},
    "en": {"path": "/en/racket-stringing-beginners-juniors/", "crumb": "Beginners and juniors", "kicker": "Guide",
           "title": "Racket stringing for beginners and juniors | Utrecht",
           "desc": "Which string and tension suit a beginner or junior? Why a soft, affordable string is often the best choice. Advice from KNLTB tennis coach Mike in Utrecht.",
           "eyebrow": "GUIDE · BEGINNERS & JUNIORS", "h1": "Stringing for<br><span>beginners and juniors.</span>", "h1_plain": "Racket stringing for beginners and juniors",
           "intro": "Beginners, or a child learning tennis, benefit most from strings that are forgiving and comfortable. An expensive pro string is usually not needed.",
           "body": "\n".join([
               sec("Choose a soft string", "A synthetic gut or multifilament is kind to your arm and gives easy power, so the ball clears the net without much effort. Good, affordable choices are <a href=\"/en/strings/pros-pro-synthetic/\">Pro’s Pro Synthetic</a> (€27.50) and <a href=\"/en/strings/babolat-synthetic-gut/\">Babolat Synthetic Gut</a> (€30)."),
               sec("Avoid polyester", "Polyester is stiff and made for players who hit hard with lots of spin. For beginners and juniors it is usually too harsh and less comfortable for the arm."),
               sec("Tension", "A tension that is not too high gives more power and comfort. Junior rackets are smaller and lighter; Mike adjusts tension to the racket and the player."),
               sec("A coach who thinks along", "Mike is a KNLTB tennis coach and works with players of every level. He helps you choose what suits where you or your child are now, without overspending."),
           ]),
           "faqs": [("Does a junior racket need restringing?", "Yes, junior rackets too. Especially if a string breaks or the strings feel slack."),
                    ("What is the cheapest option?", "Pro’s Pro Synthetic at €27.50 per racket, including strings, labour and VAT.")]},
}

# werkwijze and over-mike live in content_trust.py

GUIDE_PAGES = G
