## Toteuta yksinkertainen varastosovellus

Toteuta pieni Python-pohjainen verkkosovellus, jossa käyttäjä voi hallita usean varaston saldoja. Käytä Flaskia ja hyödynnä olemassa olevaa `Varasto`-luokkaa mahdollisuuksien mukaan.

### Käyttäjätarinat ja hyväksymiskriteerit

**Varaston luominen**

Käyttäjänä haluan luoda varaston antamalla sille nimen ja tilavuuden.

- [ ] Varastoja voi luoda useita.
- [ ] Nimi ei saa olla tyhjä ja tilavuuden on oltava positiivinen luku.
- [ ] Uuden varaston saldo on 0.

**Varastojen listaaminen**

Käyttäjänä haluan nähdä kaikki varastot ja niiden saldot.

- [ ] Listassa näkyvät kunkin varaston nimi, tilavuus ja saldo.
- [ ] Luotu varasto näkyy listassa heti.

**Tavaran lisääminen ja ottaminen**

Käyttäjänä haluan lisätä tavaraa valitsemaani varastoon ja ottaa sitä sieltä.

- [ ] Käyttäjä voi syöttää lisättävän tai otettavan positiivisen määrän.
- [ ] Onnistuneen toiminnon jälkeen päivitetty saldo näkyy listassa.
- [ ] Tilavuuden ylittävä lisäys ja saldoa suurempi otto hylätään selkeällä virheilmoituksella, eikä saldo muutu.
- [ ] Virheellinen syöte ei muuta saldoa, ja käyttäjä saa virheilmoituksen.

### Rajaus ja testaus

- Varastoja ei tarvitse muokata tai poistaa.
- Tiedot voidaan säilyttää muistissa; niiden ei tarvitse säilyä sovelluksen uudelleenkäynnistyksessä. Tietokantaa ei tarvita.
- Lisää automatisoidut testit varaston luonnille, listaukselle, lisäämiselle, ottamiselle ja edellä kuvatuille virhetilanteille.
- Dokumentoi lyhyesti sovelluksen käynnistys ja testien suoritus.

Tämä annettiin Issue- sisällöksi ja valinnaiseen syötteeseen määriteltiin varmuuden vuoksi:

Do not change, modify, or read any files outside this repo unless specified to do show and with permission only.

## Ensimmäinen koodi ja sen Review

Ajo kesti 6 minuuttia ja 15 sekuntia ja kulutti GPT-6 Luna · 6.4 AI credits. Sivuhuomiona, käytössä on oma GitHub- peruslisenssi, joten käytettävät mallit voivat poiketa Student- ohjelman malleista.

Minulla oli vaikeuksia ensin löytää oikea Review- kohta, jolla saatoin lisäohjeistaa muutoksia. Lopulta lisäsin kommentin ja käynnistin Review uudestaan. Tätä ennen olin jo käynnistänyt Review ilman kommenttia. Tämän vuoksi GitHub loi kaksi korjattavaa kohtaa. Toisessa haluttiin varmistaa atomiset operaatiot eli samaan aikaan ei voi suorittaa kahta operaatiota selainliittymässä (lisää neljä ja vähennä 5) ja toisessa varmistetiin desimaalilukujen oikea käyttö, etteivät ne hajoa liukuluvuiksi. Näihin korjauksiin kului GPT-5.6 Luna · 2.2 AI credits.

Toteutin merge GitHubin puolella.

## Muutoksien arviointi

Kokeilin käsin muutamia huonoja syötteitä (- luku, varaston tilavuuden ylitys / alitus) ja sovellus toimi. Atomisia syötteille en oikein keksinyt testaustapaa. Kun luin tarkemmin testejä ja web.py koodia, niin aloin ihmettelemään, mitä varsinaisesti koodissa on tehty atomisuuden varmistamiseksi tai miten se ylipäätänsä muodostuu ongelmaksi. Täysin varma en ole, mutta minulla on vahva epäilys mallin itselleen luomasta ongelmasta. Desimaaliongelma liukulukujen suhteen oli oikea ongelma. Yksikkötesteihin ei tullut olennaisia muutoksia, malli loi lähinnä testipatterin selainkäyttöliittymälle (web.py). Koodi oli selkeää, mutta en varsinaisesti löytänyt siitä mitään uutta, mitä itse en olisi käyttänyt tai tunnistanut ilman erillistä selonottoa.

Codecov oli aiemmin ollut 100 %, nyt yksi haara jäi käymättä läpi. Tämä johtuu mielestäni siitä, että sovelluksessa ei ole toiminnallisuutta, jolla voisi testata tätä haaraa. Tämä oikeastaan tarkoittaa, että yksi testeistä oli turha, kun sen tehtävänä oli testata jos varaston numero on suurempi kuin listassa olevat varastot. Tämän voisi testata syöttämällä osoitteeksi 2 varaston tapauksessa varasto/3.