"""Researched places for the historical atlas. Coordinates are latitude, longitude."""
PDF = 'https://www.olesnice.net/e_download.php?file=data/editor/109cs_1.pdf&original=kronika.pdf#page='
MUNI = 'https://www.olesnice.net/'
KUTL = MUNI + 'volny-cas/kultura/z-tisku/krusna-historie-hranicniho-prechodu-v-kutlu-247cs.html'
TRAIL = MUNI + 'volny-cas/sport/turisticke-stezky/'
BREW = 'https://pivoagent.cz/cz/historie'
ATLAS = 'https://archmap.cz/cs/ulice/11021'
PLAN = 'https://www.mestodobruska.cz/e_download.php?file=data%2Feditor%2F149cs_2.pdf&original=sea_zmena_1.pdf#page=80'
RUIAN_ADDRESS = 'https://vdp.cuzk.gov.cz/vdp/ruian/adresnimista/'
PLACES = []

def add(id, title, subtitle, location, events, sources, note='', *, story=(), film=None):
    PLACES.append(dict(id=id, short=title, title=title, subtitle=subtitle, location=location,
                       events=events, sources=sources, note=note, story=story, film=film))

add('zamecek','Zámeček čp. 1','Proměny rohového domu na náměstí',(50.37325,16.30983),[
 ('Rané baroko','Zděný dům na náměstí','Památkový katalog popisuje zámeček jako původní hospodu a vzácný doklad raně barokní maloměstské zástavby.'),
 ('20. století','Muzeum a knihovna','V budově bývaly společně místní muzeum a knihovna. Část sbírky darovali lidé z Olešnice.'),
 ('2004','Expozice se stěhuje','Vystavované předměty byly po letech bez údržby restaurovány a zpřístupněny v nových prostorách.')],
 [('Památkový katalog · Zámeček','https://pamatkovykatalog.cz/zamecek-12224670'),('Obec · Historie muzea',MUNI+'infocentrum/muzeum/')])
add('misijni-kriz','Misijní kříž','Barokní sousoší nad kašnou',(50.3734388,16.3104661),[
 ('1718','Kříž na náměstí','Podle nápisu, který zaznamenala Lemfeldová, byl kříž vztyčen 7. listopadu 1718. U jeho paty stojí Bolestná Panna Marie.'),
 ('1913','Oprava kříže','Kronika uvádí opravu sousoší. Kříž stojí v horní části náměstí, nad kašnou.')],
 [('Kronika, s. 59 · Památky',PDF+'58'),('Atlas české architektury · Náměstí',ATLAS)])
add('jan-nepomucky','Sv. Jan Nepomucký','Klasicistní socha na náměstí',(50.3731799,16.3101228),[
 ('1826','Zakázka místních dobrodinců','Sochu vytvořil vamberecký sochař Karel Mielnický. K místnímu památníku patří také reliéfně zdobený podstavec se schody.'),
 ('2014','Památková ochrana','Socha na dolní straně náměstí byla prohlášena za kulturní památku.')],
 [('Atlas české architektury · Náměstí',ATLAS),('Přehled památky','https://www.pamatky.cz/pamatky/socha-svateho-jana-nepomuckeho-olesnice-v-orlickych-horach')])
add('skola','Škola čp. 120','Od školních kronik k dnešní škole',(50.3717838,16.3113499),[
 ('1861','Ztracené záznamy','Při velkém požáru shořela starší školní kronika i další dokumentace. Dochované svazky začínají právě tímto rokem.'),
 ('1905','Základy nové školy','Lemfeldová zaznamenala položení základního kamene školní budovy. Z téhož roku začíná jeden z dochovaných školních svazků.'),
 ('Dnes','Škola na čp. 120','V budově působí základní a mateřská škola.')],
 [('Kronika, s. 93 · Přehled',PDF+'92'),('Obec · Školní kroniky',MUNI+'obec-7/historie/kronika-zs/'),('Česká školní inspekce · Adresa','https://portal.csicr.cz/School/691005346')])
add('pivovar-migula','Pivovar Oskara Miguly','Místo bývalého pivovaru v centru',(50.3732,16.3120),[
 ('1869','Od stavby k první várce','Stavba začala 1. srpna. Podle kroniky se už 10. prosince vařilo pivo.'),
 ('31. ledna 1870','Slavnostní otevření','Hostům z Olešnice i okolních měst čepovali při otevření zdarma.'),
 ('1924','Strojovna','Do té doby byla většina práce ruční. Pivovar dostal nové strojní vybavení.'),
 ('1945','Konec vaření','Výroba skončila po druhé světové válce.'),
 ('2004','Demolice','Nadzemní části v havarijním stavu byly z velké části zbourány.')],
 [('Kronika, s. 33 · Založení a vyobrazení pivovaru',PDF+'32'),('Olešnický list · Historie pivovaru',MUNI+'e_download.php?file=data%2Feditor%2F191cs_18.pdf&original=ole%C5%A1nicky_list_102019-web.pdf#page=3'),('Český rozhlas · Dochovaný areál','https://www.irozhlas.cz/regiony/v-olesnici-chteji-ozivit-zchatraly-pivovar-z-19-stoleti_201307291331_aholusova')],
 'Značka ukazuje přibližnou polohu bývalého areálu východně od náměstí.',
 story=(
  'Když Oskar Migula v roce 1869 přišel z Pruska do Olešnice, oženil se s Františkou Notigovou a našel společníky pro založení pivovaru. Aby byl podnik rychle hotový, platili dělníkům víc, než bývalo zvykem.',
  'Migula se později osamostatnil. Vedle pivovaru postavil obytné i hospodářské stavení a s vlastními koňmi rozvážel pivo. Na straně 33 kroniky je dobová kresba celého areálu.',
 ))
add('zbrojnice','Hasičská zbrojnice','Dům postavený vlastníma rukama',(50.3722693,16.3076551),[
 ('1971','Začátek jednání','Místní národní výbor začal projednávat výstavbu nové zbrojnice.'),
 ('1983','Přípravné práce','Na stavbě pak odpracovali členové sboru a další dobrovolníci přes deset tisíc hodin.'),
 ('1989','První slavnostní zasedání','V nové zbrojnici se konalo zasedání, na kterém byli oceněni dobrovolníci. Sál se využíval i pro obecní akce.')],
 [('Obec · Historie hasičského sboru',MUNI+'volny-cas/hasici/historie/')])
add('feistuv-kopec','Feistův kopec','Rozhledna nad Olešnicí',(50.3784776,16.3174321),[
 ('Před stavbou','Vyhlídka nad obcí','Na kopec se chodilo za výhledem a vedly sem značené pěší cesty z náměstí.'),
 ('Květen 2020','Nová rozhledna','Stavba vysoká 26 metrů vznikla jako součást česko-polského projektu Hřebenovka.'),
 ('Od roku 2020','Výhled přes hranici','Z plošiny jsou při dobré viditelnosti vidět Orlické hory, Broumovsko a polské Stolové hory.')],
 [('Obec · Rozhledna',MUNI+'infocentrum/rozhledna/')])
add('kutl','Hraniční přechod v Kutlu','Cesta mezi Olešnicí a Lewinem',(50.3819387,16.3035482),[
 ('Před rokem 1945','Cesta za prací a nákupy','Podle obecní vzpomínky lidé z Olešnice chodili přes Kutl do Lewina za prací, na nákupy i na vlak.'),
 ('Po roce 1945','Uzavřená hranice','Poválečné uzavření přerušilo běžný přeshraniční pohyb.'),
 ('21. srpna 1968','Kolony od Lewina','Kronika popisuje příjezd polských vojsk od Kutlu. Dobové hlášení potvrzuje, že toho rána byl v Olešnici na hodinu zadržen náčelník místní Veřejné bezpečnosti.'),
 ('31. května 1992','Jednodenní otevření','Obecní vzpomínka uvádí, že při prvním jednodenním otevření po poválečném uzavření prošlo přes hranici více než 700 lidí. Příležitostí byl dětský den v Lewině.')],
 [('Obec · Historie přechodu v Kutlu',KUTL),
  ('Kronika, s. 82 · Olešnice v srpnu 1968',PDF+'81'),
  ('ÚSTR · Dobové hlášení, bod 87','https://www.ustrcr.cz/data/pdf/projekty/srpen1968/srpen-zpravy-014.pdf#page=22')],
 story=(
  'Cesta přes Kutl bývala pro obyvatele Olešnice spojnicí s nádražím v Lewině. V srpnu 1968 po ní do obce přijely kolony polské armády. Lemfeldová zaznamenala, jak místní psali polské nápisy na tabule a později toho týdne u kašny vyvěsili československou vlajku na půl žerdi.',
 ),
 film={'title': 'Tři časy přechodu v Kutlu', 'caption': 'Tři časy přechodu v Kutlu · 12 s · Papírová scéna podle kroniky a obecního zpravodaje'})

add('cihalka','Horská bouda Číhalka','Hostinec pod Vrchmezím',(50.3751754,16.353594),[
 ('1869','Vinárna','Vzpomínky ve Frymburských ozvěnách kladou vznik vinárny do roku 1869.'),
 ('Počátek 20. století','Horská bouda','Josef Moschnitschka nechal objekt podle místního podání přestavět na horskou boudu.'),
 ('Před druhou světovou válkou','Hosté z lázní','Boudu navštěvovali i hosté z lázní v dnešních Dusznikách.')],
 [('Frymburské ozvěny · Pohledy do olešnické historie','https://www.novy-hradek.cz/kultura/frymburske_ozveny/fo_2019_1.pdf#page=16'),('Obec · Turistické stezky',TRAIL)])
add('hrob-moschnitschky','Hrob Josefa Moschnitschky','Les nad Číhalkou',(50.3759,16.3557),[
 ('Počátek 20. století','Hostinský na Číhalce','Josef Moschnitschka, rolník a hostinský, nechal někdejší vinárnu přestavět na horskou boudu. Vedl ji až do roku 1945.'),
 ('Červen 1945','Zabití v době poválečného odsunu','V době, kdy z Olešnice začal odsun německých obyvatel, byl majitel Číhalky zastřelen. Podle svědectví, které zaznamenal Jindřich Tluka, ho 11. června odvedli do lesa muži z pořádkového oddílu ubytovaného v chatě. Svědectví spojuje zabití se stížností na nezaplacenou útratu.'),
 ('2020','Doložený lesní hrob','Frymburské ozvěny otiskly fotografii hrobu s malým křížem. Starší článek klade hrob k okraji lesa u cesty z Číhalky k Černému kříži.')],
 [('Frymburské ozvěny 2019 · Hostinský a místo pohřbu','https://www.novy-hradek.cz/kultura/frymburske_ozveny/fo_2019_1.pdf#page=16'),('Jindřich Tluka, 2020 · Svědectví a fotografie hrobu','https://www.novy-hradek.cz/kultura/frymburske_ozveny/fo_2020_1.pdf#page=19'),('Univerzita Karlova · Poválečné násilí, s. 124','https://dspace.cuni.cz/bitstream/handle/20.500.11956/1651/DPTX_2014_1_11410_0_422743_0_162630.pdf?isAllowed=y&sequence=1#page=124')],
 'Značka ukazuje přibližný úsek cesty. Datum a motiv zabití pocházejí z později zaznamenaného svědectví. V jiném podání je místo zastřelení popsáno jako prostor za domem.')
add('svedsky-kriz','Švédský kříž','Kamenný kříž u hraniční stezky nad Číhalkou',(50.3795698,16.3606612),[
 ('1639 podle pověsti','Příběh o švédském generálovi','Jaroslava Lemfeldová zaznamenala vyprávění, že pod pískovcovým křížem leží švédský generál, který padl po prohrané bitvě roku 1639.'),
 ('2018','Kamenný kříž v lese','Terénní průvodce zachytil kříž u česko-polské hranice a popisuje jej jako smírčí kříž neznámého stáří.')],
 [('Kronika, s. 60 · Kříž nad Číhalkou',PDF+'59'),('Od kladských hranic · Terénní popis a fotografie','https://odkladskychhranic.wordpress.com/2018/11/18/pres-vrchmezi-k-tajemnemu-smircimu-krizi/'),('OpenStreetMap · Poloha kamenného kříže','https://www.openstreetmap.org/node/9741802922')],
 'Rok 1639 patří k místní pověsti. Původ kříže ani případný pohřeb pod ním nejsou doložené.')
add('prechod-cihalka','Hraniční přechod na Číhalce','Pěší cesta do Dusznik',(50.3777498,16.3625542),[
 ('Před druhou světovou válkou','Spojení s lázněmi','Přeshraniční cesty spojovaly Olešnici s okolím lázní v dnešních Dusznikách.'),
 ('1. srpna 1992','Slavnostní otevření','Přechod se otevřel při zahájení chopinovských slavností v Dusznikách. Podle obecní zprávy přešlo asi 3 600 turistů.'),
 ('Dnes','Pěší přechod','Žlutá turistická trasa vede z Olešnice kolem Číhalky ke státní hranici.')],
 [('Obec · Otevření pohraničních cest',KUTL),('Obec · Turistické stezky',TRAIL)])
add('vrchmezi','Vrchmezí / Orlica','Rozhledny na společném hřebeni',(50.3532026,16.3606826),[
 ('Konec 19. století','Hostinec a rozhledna','Heinrich Rübartsch za podpory Kladského horského spolku zřídil turistický hostinec. Poblíž stála také dřevěná rozhledna.'),
 ('Po druhé světové válce','Zaniklé stavby','Brzy po válce zmizel vrcholový hostinec i staré rozhledny.'),
 ('2020–2021','Rozhledna se vrací','Na polské straně v roce 2020 vyrostla nová rozhledna odkazující na dřívější věž. Slavnostní otevření následovalo v roce 2021.')],
 [('Obec · Historie Vrchmezí',MUNI+'infocentrum/turistika/vrchmezi/'),('Duszniki-Zdrój · Rozhledna na Orlici','https://visitduszniki.pl/wieza-na-orlicy/'),('Polské státní lesy · Otevření rozhledny','https://zdroje.wroclaw.lasy.gov.pl/widget/aktualnosci/-/asset_publisher/1M8a/content/wieza-widokowa-na-orlicy-oficjalnie-otwarta/pop_up')],
 film={'title':'Rozhledny na Vrchmezí','caption':'Rozhledny na Vrchmezí · 12 s · Papírová ilustrace podle historických pramenů'})
add('horecky','Přírodní rezervace Hořečky','Drobná horská louka u hranice',(50.3726455,16.3636473),[
 ('1994','Vyhlášení rezervace','Louka u hranice byla vyhlášena přírodní rezervací k ochraně stanoviště hořečku českého.'),
 ('2003–2014','Sledování kvetení','AOPK sledovala počet kvetoucích rostlin. Jejich množství se mezi lety výrazně měnilo.'),
 ('2026–2035','Plán péče','Nový plán navazuje na péči o louku a její ohroženou květenu.')],
 [('Ústřední seznam ochrany přírody','https://drusop.aopk.gov.cz/ost/chrobjekty/zchru/brow.php?ID=1733&SHOW_ONE=1'),('AOPK · Výsledky péče','https://aopk.gov.cz/documents/20121/1095571/Rocenka_AOPK_2014.pdf/07553545-7289-cf65-0ca0-b80d2ecbb151?t=1651648666746#page=55')])
add('hranicni-kamen-horecky','Hraniční kámen nad Hořečkami','Historický mezník u hraničního znaku 126/7',(50.3707077,16.3636529),[
 ('1767','Kámen mezi Kladskem a Opočnem','Na obou stranách kamene je vytesán rok 1767. Kladskou stranu označují iniciály FR a GG, opočenskou FRC a HO. Nápisy odkazují na pruského krále Fridricha, Kladské hrabství, knížete Rudolfa Colloreda a opočenské panství.'),
 ('2016','Mezník na hraniční stezce','Terénní reportáž zdokumentovala obě strany kamene a jeho polohu vedle současného hraničního znaku 126/7. Od louky Hořečky je to několik hraničních znaků směrem k Vrchmezí.')],
 [('Ścieżką w bok · Fotografie nápisů a poloha','https://sciezkawbok.wordpress.com/2016/06/17/granica-na-orlice/'),('Treking.cz · Trasa z Číhalky na Vrchmezí','https://www.treking.cz/treky/vrchmezi.htm'),('OpenStreetMap · Sousední hraniční znak 126/7','https://www.openstreetmap.org/node/14306385585')],
 'Značka na mapě je umístěna u sousedního novodobého hraničního znaku 126/7.')
add('frymburk','Hrad Frymburk','Panství spojené s Olešnicí',(50.3573207,16.2359444),[
 ('1354','Matouš z Frymburka','První známý držitel hradu je doložen v souvislosti s uvedením nového kněze do kostela v Olešnici.'),
 ('1537','Rozdělení panství','Jan Trčka z Lípy rozdělil frymburské panství se strýcem Zdeňkem.'),
 ('1634','Hrad v ruinách','Při konfiskaci trčkovských statků se už o Frymburku psalo jako o zbořeném hradu.')],
 [('Nový Hrádek · Historie hradu','https://www.novy-hradek.cz/?a=frymburk_historie&p=historie'),('Frymburské ozvěny · Hrad Frymburk','https://www.novy-hradek.cz/kultura/frymburske_ozveny/fo_1985_1.pdf#page=4')])
add('skutina','Tvrz Skutina','Od nedokončené tvrze k muzeu',(50.35496,16.29615),[
 ('1938','Nedokončená stavba','Před přerušením prací v září 1938 se podařilo vybetonovat dva z plánovaných objektů.'),
 ('1999','Práce dobrovolníků','Klub přátel tvrze začal obnovovat jeden z dochovaných objektů a vyklízet ho pro expozici.'),
 ('2001','Otevření muzea','Obnovený objekt byl zpřístupněn jako muzeum místní historie opevnění.')],
 [('Muzeum tvrze Skutina · Historie','https://www.skutina.cz/cs/tvrz-skutina/'),('Muzeum · Obnova a zpřístupnění','https://www.skutina.cz/cs/srub-n-s-48/')])
add('pivovar-agent','Pivovar Agent','Nový pivovar v Zeleném údolí u čp. 63',(50.3669259,16.2825948),[
 ('1902','Zájezdní hostinec U svatých','Oskar Migula nechal v Zeleném údolí postavit hostinec, ke kterému později přibyl taneční sál. Jeho tehdejší pivovar stál v centru Olešnice.'),
 ('2004–2014','Opuštěný hostinec','Podle historie areálu byl bývalý hostinec přibližně deset let bez využití.'),
 ('Říjen 2019','První várka pivovaru Agent','Agent uvařil první pivo v nově vybudovaném pivovaru v Zeleném údolí, mimo centrum obce.')],
 [('Kronika, s. 34 · Hostinec',PDF+'33'),('Pivovar Agent · Historie obou míst',BREW),('Obec · Pivovar Agent',MUNI+'volny-cas/pivovar/')])
add('hotel-jirku','Bývalý hotel Jirků','Od hostince a kina k laboratoři na čp. 14',(50.372984,16.3105594),[
 ('1861','Požár dřevěného domu','Podle kroniky shořelo starší dřevěné stavení s podloubím na místě pozdějšího hotelu.'),
 ('Po požáru','Kamenný hotel','František Jirků zde postavil kamenný dům. Později přidal patro s osmi pokoji.'),
 ('Za první republiky','Nové jméno','Nápis připomínající maršála Radeckého vystřídalo označení Hotel Jirků.'),
 ('12. října 1922','Fügnerův večer u Jirků','Sokol v hotelu uspořádal večer na počest Jindřicha Fügnera, jednoho ze zakladatelů Sokola.'),
 ('Po roce 1945','První kino v obci','Na jevišti bylo plátno, na sále promítací kabina. Kromě filmů se tu pořádala divadla, plesy a schůze.'),
 ('1956','Konec hotelového provozu','Budova potřebovala opravy. Po konci hotelu zde ještě krátce fungovala kuchyně státních statků.'),
 ('1973','Z hotelu laboratoř','Po přestavbě včetně zvýšení budovy o jedno patro zde na jaře otevřelo výzkumné pracoviště zaměřené na látky způsobující rakovinu.')],
 [('Kronika, s. 34 · Hotel Jirků',PDF+'33'),
  ('Kronika, s. 36 · Sokolské akce u Jirků',PDF+'35'),
  ('Olešnický zpravodaj 3/2007, s. 27–29 · Hotel, kino a laboratoř',MUNI+'modules/file_storage/download.php?file=9138097e%7C33#page=27'),
  ('RÚIAN · Čp. 14',RUIAN_ADDRESS+'21538514')],
 story=(
  'Při jedné z prvních sokolských slavností vyšel průvod od můstku u Maříkovy tkalcovny. Na náměstí se průvod zastavil k proslovům. Po cvičení hrála kapela a v hotelu Jirků následovala společná večeře a taneční večer.',
  'Poválečné kino využilo hotelové jeviště. Když dům převzala akademie věd, sál ustoupil výzkumnému pracovišti. Podle obecního zpravodaje se tu mimo jiné zkoumaly škodlivé látky z plísní v potravinách.',
 ),
 film={'title': 'Sokolský průvod Olešnicí', 'caption': 'Sokolský průvod Olešnicí · 12 s · Papírová scéna podle kroniky'})

add('horni-hamr','Horní hamr','Železárna poháněná vodou z Horního rybníka',(50.3725789,16.317245),[
 ('1538','Hledání železné rudy','Podle územního plánu vyslalo opočenské panství do Olešnice horníky. Rudu dobývali v lese u hranice.'),
 ('Po třicetileté válce','Rozmach železářství','Lemfeldová do tohoto období klade největší rozvoj olešnických hamrů. Mezi výrobky uvádí hřebíky, pilníky a pánve.'),
 ('Začátek 19. století','Z rybníka louka','Hráz Horního rybníka se podle územního plánu snížila a plocha rybníka se změnila v louku.')],
 [('Kronika, s. 32 · Hamry a plánek',PDF+'31'),
  ('Územní plán, s. 80 · Vodní díla a těžba',PLAN),
  ('Od kladských hranic · Poloha horního hamru','https://odkladskychhranic.wordpress.com/2018/04/10/olesnice-v-orlickych-horach/'),
  ('RÚIAN · Čp. 157',RUIAN_ADDRESS+'21539731')],
 'Značka u dnešního čp. 157 vyznačuje přibližné místo hamru.',
 story=(
  'Do Horní Olešnice se k tavírně svážela železná ruda z lesa při hranici a vápno z nedaleké vápenky. Dřevěné uhlí se pálilo v milířích. Vodu k pohonu kola dodával Horní rybník.',
  'Kronika Jaroslavy Lemfeldové obsahuje plánek s rybníkem, hamry a cestou k Číhalce. Na téže straně je i plánek hamru v Dolní Olešnici.',
 ),
 film={'title':'Voda pro horní hamr','caption':'Voda pro horní hamr · 10 s · Stylizovaná papírová scéna podle kroniky'})

add('dolni-rybnik','Dolní rybník a hamr','Zaniklý rybník u Olešenky',(50.3699742,16.2919992),[
 ('Za provozu hamru','Rybník pohání buchar','Voda z Dolního rybníka poháněla těžké kladivo na zpracování železa.'),
 ('Pozdější nález','Základy pod zemí','Územní plán připomíná, že se při kopání studny odkrylo základové zdivo někdejších hamrů.'),
 ('Dnes','Louky u čp. 58','Místo bývalého rybníka připomíná poloha luk u dnešního domu čp. 58.')],
 [('Kronika, s. 32 · Plánek Dolní Olešnice',PDF+'31'),
  ('Územní plán, s. 80 · Dolní rybník a buchar',PLAN),
  ('RÚIAN · Čp. 58',RUIAN_ADDRESS+'21538883')],
 'Značka u čp. 58 ukazuje přibližnou polohu. Rozsah bývalého rybníka v mapě vyznačený není.',
 story=(
  'Hamry stály za kovárnou u Dolního rybníka. Na plánku v kronice se dá sledovat cesta vody: z rybníka vedla propustí pod silnicí a vracela se do Olešenky.',
 ))

add('vogeluv-mlyn','Vogelův mlýn čp. 150','Od mletí obilí k šesti tkalcovským stavům',(50.3707778,16.3197778),[
 ('Před rokem 1910','Mlýn Adolfa Černého','U Olešenky pracoval mlýn Adolfa Černého, v pramenech psaného také Czerny.'),
 ('1910','Šest tkalcovských stavů','Johann Schmidt tu podle databáze vodních mlýnů zřídil malou tkalcovnu se šesti stavy.'),
 ('1919','Konec mletí','Databáze klade ukončení mletí až do tohoto roku. Zřízení tkalcovny a konec mletí tak dělilo devět let.')],
 [('Vodní mlýny · Vogelmühle čp. 150','https://www.vodnimlyny.cz/mlyny/objekty/detail/6079-vogelmuhle'),
  ('Územní plán, s. 80 · Mlýny, pily a tkalcovny',PLAN)],
 'Budova je nepřístupná. Značka ukazuje historické místo.',
 story=(
  'Začátkem 20. století se v Olešnici několik mlýnů a pil proměnilo v tkalcovny. U tohoto mlýna známe i počet stavů, které tu Johann Schmidt zřídil.',
  'Podobný svět strojů poznal v Horní Olešnici Josef Utz. Zkušenosti z tkalcovny pak uplatnil ve svém mechanickém betlému.',
 ),
 film={'title':'Z mlýna tkalcovna','caption':'Z mlýna tkalcovna · 10 s · Stylizovaná papírová scéna'})

add('vapenka-cihalka','Vápenka a lom nad Číhalkou','Od vápence v lomu k pálenému vápnu',(50.3738889,16.3598056),[
 ('Za provozu vápenky','Lámání, mletí a pálení','U Číhalky se podle kroniky vápenec lámal, mlel a pálil. Vápno se vozilo i k olešnickým hamrům.'),
 ('1895','Konec výroby','Podle Lemfeldové se pálení vápna přestalo vyplácet.'),
 ('Po roce 1950','Snaha obnovit vápenku','Předseda místního národního výboru Antonín Pol se zasazoval o obnovu zaniklé vápenky. Kronika jeho snahu zaznamenala v zápisu k roku 1952.')],
 [('Kronika, s. 24 · Pálení vápna u Číhalky',PDF+'23'),
  ('Kronika, s. 32 · Vápno pro hamry',PDF+'31'),
  ('Kronika, s. 72 · Snaha o obnovu vápenky',PDF+'71'),
  ('Muzeum východních Čech · Poloha odvalu','https://www.muzeumhk.cz/images/acta-musei/acta-40/acta-musei-40-02-kucera-samkova-150dpi.pdf#page=4'),
  ('Územní plán, s. 80 · Vápenka nad Číhalkou',PLAN)],
 'Značka ukazuje doložený odval pod cestou jihovýchodně od Číhalky. Poloha samotné pece je přibližná.',
 story=(
  'Na svahu nad Číhalkou leží odval, hromada kamene z někdejší těžby. Nedaleko odtud se z vápence pálením vyrábělo vápno. Kronika spojuje vápenku s tavírnou v Horní Olešnici, kam odtud vozili vápno ke zpracování rudy.',
 ),
 film={'title': 'Od vápence k hamru', 'caption': 'Od vápence k hamru · 12 s · Stylizovaná papírová scéna'})

add('rudne-jamy','Rudné jámy nad Číhalkou','Stopy po dolování železné rudy v hraničním lese',(50.3772,16.3532),[
 ('1538','Horníci z Opočna','Územní plán uvádí, že opočenské panství vyslalo do Olešnice horníky hledat železnou rudu.'),
 ('Za provozu dolů','Ruda putuje do tavírny','Rudu z hraničního lesa zpracovávala tavírna v Horní Olešnici. Pro její vodní kolo sloužil Horní rybník.'),
 ('Stopy v lese','Zasypané šachty','Místopisný popis zmiňuje větší trychtýřovitou jámu a drobnější prohlubně. Vykládá je jako pozůstatky zasypaných šachet.')],
 [('Územní plán, s. 80 · Rudné jámy a štola v Grenzwaldu',PLAN),
  ('Kronika, s. 32 · Ruda z hraničního lesa',PDF+'31'),
  ('Místopis Číhalky · Popis polohy a pozůstatků','https://severovychod.estranky.cz/clanky/orlicke-hory/cihalka.html')],
 'Značka vyznačuje přibližnou část lesa severozápadně od Číhalky. Polohu jednotlivých jam a štoly zatím neznáme přesně.',
 story=(
  'V hraničním lese, kterému se říkalo Grenzwald, se dobývala železná ruda. Podle územního plánu vedla od šachet štola směrem k cestě na hraniční přechod. Ruda putovala do údolí k hamrům, kde se využívaly také voda z rybníků, vápno z vápenky a dřevěné uhlí.',
 ))

add('sokolska-plovarna','Zaniklá sokolská plovárna','Koupaliště v Tyršově sadu pod Červeným kopcem',(50.3729917,16.3162),[
 ('9. srpna 1933','Začátek stavby','Podle projektu inženýra Frimla se vykopalo dno a postavila hráz. Dobrovolníci odpracovali tisíc hodin bez odměny.'),
 ('7. října 1933','Napouštění koupaliště','Po necelých dvou měsících se do nové nádrže pustila voda.'),
 ('Konec roku 1933','Voda, kabiny a led','Sokol se přel s Bubeníčkem o vodu pro sousední vodní dílo. Kronika zmiňuje kabiny na betonových pilířích a dohodu o vysekávání ledu na prodej.'),
 ('2019','Z plovárny zbývá rybník','V rozhlasovém rozhovoru nad starou pohlednicí připomíná archeolog Bohumír Dragoun, že voda zůstala, zatímco vybavení plovárny zmizelo.')],
 [('Kronika, s. 37 · Vznik Tyršova sadu',PDF+'36'),
  ('Kronika, s. 38 · Stavba plovárny a dobový snímek',PDF+'37'),
  ('Český rozhlas · Plovárna na pohlednici','https://hradec.rozhlas.cz/jak-vypadalo-osidlovani-orlickych-hor-muzeme-ho-prirovnat-ke-kolonizaci-divokeho-7978012'),
  ('Preslia · Poloha bývalého koupaliště','https://preslia.cz/map/pdf?id=35#page=116')],
 story=(
  'Sokolové koupili louku za Bubeníčkovou tkalcovnou a rozdělili ji na hřiště, cvičiště a koupaliště. Nejvíc práce dala plovárna. Na fotografii v kronice je vidět oblý břeh i řada kabin.',
 ),
 film={'title': 'Stavba sokolské plovárny', 'caption': 'Stavba sokolské plovárny · 12 s · Papírová scéna podle kroniky a dobového snímku'})

add('povoden-1998','Povodeň na Olešence v roce 1998','Přívalová voda a zásah místních hasičů',(50.37209,16.31123),[
 ('22.–23. července 1998','Noční přívalové deště','Silné bouřky rozvodnily Olešenku i další horské toky. Lesy ČR zaznamenaly ničivý průtok také na Bělidle, přítoku Olešenky.'),
 ('Červenec 1998','Zásah v obci','Místní hasiči čerpali vodu ze sklepů, čistili studny a odstraňovali překážky, které se hromadily u mostů.'),
 ('25.–27. července 1998','Obnova dodávek pitné vody','Po zaplavení prameniště v Ruském údolí obec vyzývala k šetření vodou. Dodávku pitné vody obnovila až po kontrole vzorků.'),
 ('Březen 2002','Místní varovný systém','ČHMÚ uvedl v Olešnici do provozu vzorový systém včasného varování před povodněmi.')],
 [('Obecní kronika, s. 514–515 · Noc povodně a evakuace','https://ekroniky.cz/wp-content/uploads/2025/09/2C-compressed.pdf#page=98'),
  ('Obecní kronika, s. 516–518 · Pitná voda a opravy','https://ekroniky.cz/wp-content/uploads/2025/09/2C-compressed.pdf#page=100'),
  ('Obec · Zásah hasičů při povodni','https://www.olesnice.net/volny-cas/hasici/historie/'),
  ('Povodí Labe · Průběh povodně na Olešence','https://www.pla.cz/planet/public/dokumenty/publikace/Povodne_1998_po_10_let.pdf#page=4'),
  ('Lesy ČR · Povodeň na Bělidle a v Olešnici','https://lesycr.cz/tiskova-zprava/vyroci-10-let-od-katastrofalnich-povodni-na-rychnovsku/'),
  ('ČHMÚ · Varovný systém, 2002','https://www.chmi.cz/documents/42501/55105/Meteo-2002-05.pdf/2d9ed588-de0b-b0c8-38d0-bddb58cda2a1?t=1755527705669#page=10'),
  ('Povodňový plán · Vodočet na mostě u školy','https://www.edpp.cz/evidencni-list/olesnice-v-orlickych-horach-olesenka-?pdf=1')],
 'Zprávu o protržené hrázi při této povodni se zatím nepodařilo ověřit ani přiřadit ke konkrétnímu rybníku.',
 story=(
  'Déšť zesílil už během večerního jednání zastupitelstva. Zdeněk Bachura v obecní kronice vzpomíná, jak před rozedněním vyrazil k prameništi v Ruském údolí a pak pokračoval pěšky směrem k Číhalce. U Jurášky mezitím děti z letního tábora převedli do hlavní budovy chaty.',
  'Zastávka je u mostu před školou, kde se sleduje hladina Olešenky. Kronika zmiňuje opravy břehů i u školy.',
 ))

add('pomnik-ruske-udoli','Sokolský pomník v Ruském údolí','Kámen na místě nálezu neznámého vojáka',(50.3589167,16.3346667),[
 ('Začátek roku 1920','Nález v údolí','Pohraniční stráž a dřevaři našli u lesní cesty mrtvého muže. Kronika ho označuje za neznámého ruského zajatce, který umrzl.'),
 ('Po vzniku místního Sokola','Dvě pamětní místa','Na návrh člena Šťovíčka zřídili Sokolové jednu připomínku na místě nálezu a druhou na hřbitově, kde byl muž pohřben.'),
 ('31. srpna 2007','Obnova pamětní desky','Obecní zpravodaj zaznamenal osazení nové desky, kterou podle nalezené matrice nechal zhotovit Milan Tuček.')],
 [('Kronika, s. 37 · Dva sokolské pomníky',PDF+'36'),
  ('Spolek pro vojenská pietní místa · Evidence a poloha','https://www.vets.cz/vpm/mista/obec/2749-olesnice-v-orlickych-horach/'),
  ('AOPK · Orlické hory – sever','https://portal.nature.cz/cs/web/cz/w/uzemi-2705'),
  ('Olešnický zpravodaj, s. 18–19 · Nález a obnova desky',MUNI+'modules/file_storage/download.php?file=9138097e%7C33#page=18')],
 story=(
  'Balvan s deskou v Ruském údolí byl jednou ze dvou připomínek téhož člověka. Podle obecního zpravodaje se údolí dříve říkalo Kohlagraben. Dnešní název připomíná událost z roku 1920.',
  'Lesnatým údolím teče Olešenka. Ruské údolí patří do první zóny CHKO a do evropsky významné lokality Orlické hory – sever.',
 ))

add('hrbitov-sokol','Sokolská připomínka na hřbitově','Evidované místo pohřbu u kostela',(50.3739139,16.3092667),[
 ('1920','Pohřeb neznámého vojáka','Podle kroniky byl muž nalezený v Ruském údolí pohřben na místním hřbitově.'),
 ('Po vzniku místního Sokola','Připomínka u hrobu','Kronika zmiňuje pomník, který Sokolové zřídili na hřbitově. Spolek pro vojenská pietní místa zde eviduje neoznačené místo pohřbu.')],
 [('Kronika, s. 37 · Pohřeb a hřbitovní pomník',PDF+'36'),
  ('Spolek pro vojenská pietní místa · Evidence hrobu','https://www.vets.cz/vpm/mista/obec/2749-olesnice-v-orlickych-horach/')],
 'Značka ukazuje přibližné místo u kostela podle evidence. Přesnou polohu hrobu ani dochování původního pomníku nemáme ověřené.',
 story=(
  'Sokolové připomněli neznámého muže v místě, kde ho lidé našli, i tam, kde ho pohřbili. Lesní kámen s deskou najdete v atlasu na samostatné zastávce.',
 ))

add('pod-vrchmezim','Přírodní rezervace Pod Vrchmezím','Horský smíšený les na severním svahu',(50.357671,16.361786),[
 ('8. července 1960','Vyhlášení rezervace','Rezervace o rozloze přes 15 hektarů chrání původní smíšený horský les.'),
 ('1962','První soupis rezervací','Soupis popsal zdejší porost jako starou smíšenou klenovou bučinu.'),
 ('2024–2032','Plán péče','Plán péče popisuje dřívější lesní hospodaření a stav porostů, kde vedle buku a klenu roste horský smrk.')],
 [('AOPK · Charakteristika rezervace','https://portal.nature.cz/cs/web/cz/w/uzemi-237'),
  ('AOPK · Plán péče a historie lesa','https://aopk.gov.cz/data1/web/uredni_deska/attachments/85EE82D90E3E29E4C12589B2004D4764/Pl%C3%A1n%20p%C3%A9%C4%8De%20PR%20Pod%20Vrchmez%C3%ADm.pdf#page=15')],
 'Bod v mapě označuje polohu rezervace.',
 story=(
  'Pod hřebenem Vrchmezí rostou vedle smrků také buky a javory kleny. AOPK uvádí místní horské smrky jako zdroj osiva pro jejich odolnost v horském prostředí.',
 ),
 film={'title': 'Rok v lese pod Vrchmezím', 'caption': 'Rok v lese pod Vrchmezím · 12 s · Papírová ilustrace ročních období'})

add('pansky-vrch','Louky na Panském vrchu','Evropsky významná lokalita nad Olešenkou',(50.377778,16.326667),[
 ('15. dubna 2005','První vyhlášení','Území o rozloze zhruba 69 hektarů bylo vyhlášeno evropsky významnou lokalitou.'),
 ('Péče o louky','Pastva a seč','Podle AOPK pomáhala občasná pastva ovcí udržovat smilkové trávníky. Předmětem ochrany jsou také extenzivně sečené louky a vlhkomilné porosty.')],
 [('AOPK · Panský vrch','https://portal.nature.cz/w/uzemi-2706'),
  ('Natura 2000 · Rozloha a souřadnice','https://eur-lex.europa.eu/eli/dec_impl/2021/161/oj/pol/pdf#page=34')],
 'Značka ukazuje orientační polohu chráněného území. Hranice jsou v odkazu na AOPK.',
 story=(
  'Na svazích Panského vrchu leží největší celek smilkových trávníků v Orlických horách. Mezi loukami jsou prameniště, jednotlivé stromy a hromady kamení, které lidé sesbírali z okolní půdy. Dole u Olešenky přecházejí sušší trávníky do vlhkých luk.',
 ))

add('jasan-olesnice','Památný jasan v Olešnici','Jasan ztepilý u čp. 191',(50.3755556,16.3282417),[
 ('3. ledna 1996','Ochrana památného stromu','Nabylo účinnosti rozhodnutí o ochraně jasanu ve stráni nad čp. 191.'),
 ('2025','Přehled památných stromů','Návrh plánu péče o CHKO Orlické hory uvádí strom pod číslem 101428.')],
 [('Územní plán, s. 81 · Památný jasan',PLAN.rsplit('#',1)[0]+'#page=81'),
  ('MŽP · Návrh plánu péče o CHKO, příloha k památným stromům','https://mzp.gov.cz/cz/system/files?file=2025-05%2FOUOPK_Navrh_Planu_pece_o_CHKO_Orlicke_hory_26052025.pdf#page=145'),
  ('Východní Čechy · Poloha stromu','https://www.vychodni-cechy.info/olesnice-v-orlickych-horach/13_49981_jasan-v-olesnici-pamatny-strom/')],
 story=(
  'V horní části Olešnice stojí chráněný jasan ztepilý. Územní plán u něj uvádí obvod kmene 550 centimetrů.',
 ))

add('narodni-dum','Národní dům čp. 104','Ustavující schůze Sokola a turistický hotel',(50.3726992,16.3116158),[
 ('1921','Dům přebírá Národní jednota severočeská','Podle kroniky měl dům několik nájemníků, mezi nimi i lékaře Julia Elbogena. V květnu se 36 lidí z Olešnice přihlásilo k Sokolu v Novém Hrádku.'),
 ('1922','Ustavující schůze Sokola','Nová olešnická odbočka si v Národním domě zvolila starostou Josefa Velinského a náčelníkem Adolfa Soumara mladšího.'),
 ('1930','Turistický hotel','Po úpravách za pomoci příznivců z Nového Města otevřel dům pod názvem Turistický hotel. Sloužil jako společenské středisko i ubytování.'),
 ('27. září 1945','Obnovení jednoty','Podle kroniky se v Národním domě po osvobození sešli dřívější členové Sokola i noví obyvatelé obce.')],
 [('Kronika, s. 35–37 · Hotel a vznik odbočky',PDF+'34'),
  ('Kronika, s. 39 · Obnovení Sokola',PDF+'38'),
  ('Adresář · Penzion Národní dům, čp. 104','https://www.zlatestranky.cz/profil/H479961'),
  ('RÚIAN · Čp. 104',RUIAN_ADDRESS+'21539324')],
 'Poloha vychází z pozdějšího adresáře, který uvádí Národní dům na čp. 104 za náměstím.',
 story=(
  'Když olešnický Sokol začínal, cvičil prostná uvnitř Národního domu. Venku měli členové na Soumarově dvoře hrazdu vypůjčenou z Nového Hrádku. K větším slavnostem využívali i sál hotelu Jirků.',
 ))

add('pranyr','Olešnický pranýř','Pískovcový sloup z dolní části náměstí',(50.37193,16.31115),[
 ('1718','Sloup objednává rychtář','Rychtář Daniel Jeroným Stonner získal souhlas hraběte Jeronýma Colloreda. Obec podle kroniky zaplatila kameníkovi z Vambeřic 30 zlatých.'),
 ('Dnes','Zlomek sloupu před školou','Z někdejšího pranýře se zachovala asi metr vysoká část pískovcového sloupu s otvory pro železné součásti.')],
 [('Kronika, s. 15 · Objednávka pranýře',PDF+'14'),
  ('Památkový katalog · Popis a dnešní umístění','https://pamatkovykatalog.cz/pranyr-786375'),
  ('Atlas české architektury · Pranýř před školou','https://www.archmap.cz/cs/objekt/22301')],
 'Značka vyznačuje přibližné dnešní místo v zeleni před školou.',
 story=(
  'Sloup stál původně dole na náměstí jako viditelné znamení soudní pravomoci. Kronika čerpá ze staré rychetní knihy a zachovala jméno rychtáře i částku, kterou obec za práci zaplatila.',
 ))

add('zelinkuv-mlyn','Zelinkův mlýn ve Rzech','Mlýn, který po požáru vystřídala tkalcovna',(50.3645278,16.2778611),[
 ('1654','Mlýn o jednom kole','V berní rule je podle databáze Vodní mlýny zapsán mlynář Jiří Obc a jeho mlýnec o jednom kole.'),
 ('Konec 19. století','Požár mlýna','Podle vzpomínky kronikáře Antonína Boše vyhazoval nájemce Kubín z hořící mlýnice pytle obilí a mouky, aby zachránil, co lidé přivezli k semletí.'),
 ('1901','Tkalcovna Františka Hejzlara','Budovu postavili bratři Novotní z Dobrušky. Když ji převzal František Hejzlar, pracoval podle databáze až se 24 stavy.'),
 ('1950','Stavy se zastavily','Databáze klade ukončení provozu tkalcovny do roku 1950.')],
 [('Kronika Dlouhého a Rzů · Zápis o požáru','https://www.novy-hradek.cz/kultura/historicke_kroniky/kronika_dlouhe-rzy_31-48.pdf#page=25'),
  ('Kronika Olešnice, s. 41 · Zmínka o požáru',PDF+'40'),
  ('Vodní mlýny · Poloha, provoz a Bošovo vyprávění','https://www.vodnimlyny.cz/mlyny/objekty/detail/879-zelinkuv-mlyn')],
 'Kronika Dlouhého a Rzů klade požár na 28. prosince 1898, databáze Vodní mlýny do roku 1899. Areál je nepřístupný.',
 story=(
  'Když mlýn vyhořel, na jeho místě vznikla tkalcovna. Podle Bošova vyprávění bratři Novotní šetřili, kde se dalo, a pořídili použité stavy i okna. Podobná proměna čekala proti proudu Olešenky také Vogelův mlýn.',
 ),
 film={'title': 'Od mlýna k tkalcovně', 'caption': 'Od mlýna k tkalcovně · 12 s · Papírová scéna podle vyprávění Antonína Boše'})

add('kostel-sedlonov','Kostel Všech svatých v Sedloňově','Někdejší farnost Olešnice a příběh dvou zvonů',(50.3409306,16.3137056),[
 ('1711','Dokončení barokního kostela','Podle obce se ze staršího dřevěného kostela dochoval oltář svaté Markéty, dnes v boční kapli.'),
 ('1743 a 1853','Farní spojení s Olešnicí','Kronika uvádí, že olešnický kostel patřil k sedloňovské faře. Pokus osamostatnit faru v roce 1743 měl krátké trvání. Farní postavení získala Olešnice znovu v roce 1853.'),
 ('Obě světové války','Zabavené zvony','Sedloňov přišel o zvony za první světové války. Ve dvacátých letech pořídil nové, i ty byly za druhé světové války zabaveny.'),
 ('1992','Nové zvony na věži','Na zvon Všech svatých přispěli němečtí rodáci, na zvon svaté Markéty obyvatelé obce.')],
 [('Obec Sedloňov · Kostel a zvony','https://sedlonov.cz/pamatky'),
  ('Kronika Olešnice, s. 29 · Farní příslušnost',PDF+'28'),
  ('Památkový katalog · Kostel Všech svatých','https://pamatkovykatalog.cz/kostel-vsech-svatych-s-ohrazenim-785475'),
  ('Východní Čechy · Poloha kostela','https://www.vychodni-cechy.info/sedlonov/13_43655_kostel-vsech-svatych/')],
 story=(
  'Podle místní pověsti zapomněl sedloňovský konšel cestou k malíři, kterou světici má nechat namalovat. Objednal tedy obraz Všech svatých. Stará patronka svatá Markéta má v kostele vlastní oltář a kolem jejího svátku se podle obce slaví pouť.',
 ))

add('nadrazi-lewin','Nádraží Lewin Kłodzki','Kam se z Olešnice chodilo přes Kutl na vlak',(50.4055472,16.2744592),[
 ('1902–1905','Nádraží západně od města','Podle polského památkového katalogu vznikl západně od města nádražní areál s dřevěnou staniční budovou.'),
 ('8. července 1905','Slavnostní příjezd vlaku','Přeshraniční historická publikace zaznamenává příjezd prvního vlaku z Dusznik do nového lewinského nádraží.'),
 ('Před rokem 1945','Pěšky z Olešnice na vlak','Podle vzpomínky v Olešnickém zpravodaji se přes Kutl chodilo do Lewina na vlak, ale také za prací a nákupy.')],
 [('Polský památkový ústav · Historické jádro Lewina a nádraží','https://zabytek.pl/pl/obiekty/lewin-klodzki-miasto-i-zabudowa'),
  ('Historie Lewina, s. 26 · První vlak a dobový pohled','https://www.novy-hradek.cz/udalosti/levin2023/publikace.pdf#page=26'),
  ('Olešnice · Cesty přes Kutl',KUTL),
  ('PKP PLK · Poloha železniční zastávky','https://portalpasazera.pl/en/KatalogStacji?stacja=Lewin+K%C5%82odzki')],
 story=(
  'Cesta přes Kutl pro některé Olešničany nekončila v Lewině na náměstí. Pokračovali ještě k nádraží na západním okraji města, odkud železnice vedla ke Kudowě i směrem na Duszniki a Kłodzko.',
 ))

add('viadukt-lewin','Železniční viadukt v Lewině','Šest kamenných oblouků přes údolí Bystřice',(50.407062,16.281609),[
 ('1903–1904','Stavba viaduktu','Podle průvodce kladského okresu začala stavba na podzim 1903 a skončila v říjnu 1904. Polský památkový ústav uvádí jako stavební materiál pískovec z Radkówa.'),
 ('1905','Vlaky přes údolí','Viadukt byl uveden do provozu jako součást železnice z Kłodzka do Kudowy.'),
 ('2005','Pamětní deska pro stavitele','Obyvatelé Lewina nechali do kamenné konstrukce vsadit desku připomínající lidi, kteří most stavěli.')],
 [('Kladský okres · Stavba a pamětní deska','https://powiat.klodzko.pl/download/attachment/175/zyjemy_razem-atrakcje_pogranicza_klodzko-orlickiego.pdf#page=39'),
  ('Polský památkový ústav · Historické jádro a viadukt','https://zabytek.pl/pl/obiekty/lewin-klodzki-miasto-i-zabudowa'),
  ('Národní muzeum ve Vratislavi · Dobová fotografie','https://muzeumcyfrowe.mnwr.pl/obiekt/lewin-klodzki-pow-klodzki-lewin-hummelstadt-kreis-glatz-wiadukt-kolejowy'),
  ('Monografie dolnoslezských mostů, s. 314 · Fotografie pamětní desky','https://dbc.wroc.pl/Content/125717/Malec_Wybrane_mosty_i_wiadukty_Dolnego_Slaska.pdf#page=24'),
  ('OpenStreetMap · Poloha viaduktu','https://www.openstreetmap.org/way/292879368')],
 story=(
  'Kamenný viadukt převádí železnici v oblouku přes údolí potoka Bystřice, v Polsku zvaného Bystra nebo Klikawa. Na dobové fotografii z vratislavského muzea je vidět vlak na mostě i silnice pod ním.',
 ),
 film={'title': 'Šest oblouků nad Lewinem', 'caption': 'Šest oblouků nad Lewinem · 12 s · Papírová scéna podle historických pramenů'})

add('rynek-lewin','Náměstí v Lewině','Mariánský sloup, požár a domy obchodníků s plátnem',(50.4056275,16.2908251),[
 ('1687 a 1717','Sloup a socha na rynku','Polský památkový ústav datuje mariánský sloup do roku 1687 a sochu svatého Jana Nepomuckého do roku 1717.'),
 ('1772–1776','Obnova po požáru','Po požáru v roce 1772 vedl stavitel Müller z Kłodzka obnovu radnice a většiny domů na náměstí. Práce se hradily z pruské královské pokladny.'),
 ('1902','Kašna na náměstí','Po výsadbě lip a zahradních úpravách náměstí přibyla podle památkového katalogu kašna.')],
 [('Polský památkový ústav · Historické jádro a náměstí','https://zabytek.pl/pl/obiekty/lewin-klodzki-miasto-i-zabudowa'),
  ('Polský památkový ústav · Dům obchodníka Straucha','https://zabytek.pl/pl/obiekty/lewin-klodzki-dom-kupca-straucha'),
  ('OpenStreetMap · Poloha náměstí','https://www.openstreetmap.org/node/8420879949')],
 story=(
  'Na kamenných portálech některých domů na náměstí lze podle památkového katalogu najít kotvy. Byly znakem cechu obchodníků s plátnem. Jedním z nich byl Ignatius Strauch, jehož dům stojí na náměstí pod dnešním číslem 18.',
 ))
