"""Researched places for the historical atlas. Coordinates are latitude, longitude."""
PDF = 'https://www.olesnice.net/e_download.php?file=data/editor/109cs_1.pdf&original=kronika.pdf#page='
MUNI = 'https://www.olesnice.net/'
KUTL = MUNI + 'volny-cas/kultura/z-tisku/krusna-historie-hranicniho-prechodu-v-kutlu-247cs.html'
TRAIL = MUNI + 'volny-cas/sport/turisticke-stezky/'
BREW = 'https://pivoagent.cz/cz/historie'
ATLAS = 'https://archmap.cz/cs/ulice/11021'
PLACES = []

def add(id, title, subtitle, location, events, sources, note=''):
    PLACES.append(dict(id=id, short=title, title=title, subtitle=subtitle, location=location,
                       events=events, sources=sources, note=note))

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
 ('1869–1870','První výstav','Oskar Migula založil pivovar roku 1869. Slavnostní otevření s prvním výstavem se konalo 31. ledna 1870.'),
 ('1924','Strojovna','Do té doby byla většina práce ruční. Pivovar dostal nové strojní vybavení.'),
 ('1945','Konec vaření','Výroba skončila po druhé světové válce.'),
 ('2004','Demolice','Nadzemní části v havarijním stavu byly z velké části zbourány.')],
 [('Olešnický list · Historie pivovaru',MUNI+'e_download.php?file=data%2Feditor%2F191cs_18.pdf&original=ole%C5%A1nicky_list_102019-web.pdf#page=3'),('Český rozhlas · Dochovaný areál','https://www.irozhlas.cz/regiony/v-olesnici-chteji-ozivit-zchatraly-pivovar-z-19-stoleti_201307291331_aholusova')],
 'Značka ukazuje přibližnou polohu bývalého areálu východně od náměstí.')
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
 ('31. května 1992','Jednodenní otevření','Přechod byl poprvé po 47 letech otevřen na jeden den. Využilo toho přes 700 lidí.')],
 [('Obec · Historie přechodu v Kutlu',KUTL)])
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
 [('Obec · Historie Vrchmezí',MUNI+'infocentrum/turistika/vrchmezi/'),('Duszniki-Zdrój · Rozhledna na Orlici','https://visitduszniki.pl/wieza-na-orlicy/'),('Polské státní lesy · Otevření rozhledny','https://zdroje.wroclaw.lasy.gov.pl/widget/aktualnosci/-/asset_publisher/1M8a/content/wieza-widokowa-na-orlicy-oficjalnie-otwarta/pop_up')])
PLACES[-1]['film'] = {'title':'Rozhledny na Vrchmezí','caption':'Rozhledny na Vrchmezí · 12 s · Papírová ilustrace podle historických pramenů'}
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
add('hotel-jirku','Bývalý hotel Jirků','Hostinec na dolní straně náměstí',(50.37308,16.31032),[
 ('1861','Požár dřevěného domu','Podle kroniky shořelo starší dřevěné stavení s podloubím na místě pozdějšího hotelu.'),
 ('Po požáru','Kamenný hotel','František Jirků zde postavil kamenný dům. Později přidal patro s osmi pokoji.'),
 ('Za první republiky','Nové jméno','Nápis připomínající maršála Radeckého vystřídalo označení Hotel Jirků.')],
 [('Kronika, s. 34 · Hotel Jirků',PDF+'33')],
 'Značka ukazuje dolní část náměstí podle popisu v kronice a místopisných pramenech.')
