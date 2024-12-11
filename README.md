# **Asennon tunnistin Projekti**
 2 vuoden opintojen Tietoliikenteen syksyn sovellusprojekti.

**Ryhmä 3**
Tekijät:
* JarLaakkonen.
* Braltzu.
  
  



# *Esittely*

Projektin tavoitteena on toteuttaa järjestelmä, jossa Gy-61-kiihtyvyyssanturi yhdistetään nRF5340-Nordic-piirilevyyn ja anturi keräämä data siirretään Bluetoothin kautta Raspberry Pille.  Rasberry Pi välittää tämän datan serverille, jossa on MySQL-tietokanta. Tietokantaan kerätyn datan avulla koulutamme algoritmin, joka tunnistaa anturin asennon. Lopullisena tavoitteena on siirtää algoritmi takaisin Nordic-piirilevylle, jolloin laitteen toiminta on itsenäinen. 
Arkkitehtuuri
Projekti on kohtalaisen yksinkertainen, mutta toimiva. Siinä yhdistetään seuraavat komponentit. Alempana löytyy tarkemmat tiedot toiminnasta. (KUVA 1)
1.	Gy61 anturi. (Tuottaa tarvittavan datan.).
2.	Nordic nRF5340-kehitysalusta. (Bluetooth low energy. Datan käsittelyyn ja lähettämiseen.)
3.	Rasberry Pi. (Datan välittämiseen ja esikäsittely)
4.	Virtualisoitu Ubuntu Linux Server (tietokantaympäristö).
<img src="ArkkitehtuuriKaavake.png">
(KUVA. 1 projektin koko arkkitehtuuri)

*<ins>Laitteen Toiminta
 Komponentit</ins>* \
•	Gy-61 anturi \
Gy-61 anturi on yksinkertainen ja luotettava 3 kolmiasentoinen kiihtyvyysmittari, joka toimii 3,3 V. Anturissa on kuitenkin sisään rakennettu jännitteensäädin, joka mahdollistaa tulojännitteen olevan 5–3,3 V. Tämä mahdollistaa loistavan yhteensopivuuden monen kehitysalustan kanssa.

•	Nordic NRF53450 kehitys alusta. \
NRF5340 on loistava energiatehokas kehitysalusta, joka tukee Bluetooth Low Energy -yhteyttä. Projektin alussa sen päätoiminta on mahdollistaa BLE kommunikaatio anturin ja Rasberry Pi:n välillä ja mahdollistaa tiedon siirron vähäisellä energiakulutuksella.  Datan keruun jälkeen on tarkoitus tehdä K-algoritmi ja laittaa opetettu data kehitysalustalle.

•	Rasberry Pi \
Rasberryn tarkoitus on ottaa vastaan nRD53450 kehitysalustalta anturin data. Tämä datan vastaanottava ohjelma on kirjoitettu pythonilla ja siinä hyödynnetään Bleak ja Mysql connector kirjastoa. Data lähetetään tämän jälkeen Linux serverille. Rasberry on hyvä tapa opetella Linux käyttöjärjestelmän perusteita ja hyvä välikäsi datan lähetyksille.

•	Ubuntu Linux Serveri \
Ubuntu serveri, jota käytämme, on virtualisoitu isommalla serveri kompleksissa. Palvelimella toimii MySQL tietokanta, jolla lähetämme ja vastaan otamme datan. 

•	Tietokanta \
Tietokantamme toimii virtualisoidussa Linux palvein ympäristössä. Alla oleva kuva näyttää tietokantamme muodon (kuva 2.). Tarvittava tietokanta projektiin ei ole monimutkainen, mutta sisältää kaikki tarvittava tieto. Tietokannassa on pelkästään tarvittavat tiedot, eli mittaus id, aika milloin data on viety tietokantaan ja itse mittaus data. Itse dataan sisältyy A arvo eli anturin asento mittaus tilanteessa ja X,Y,Z Akselin mittaus tulos.
<img src="kuva2.png">
(Kuva 2. tietokanta arkkitehtuuri.)

 
# Koodit

•	**<ins>Datan keräys</ins>**\
Koodi keräystä varten on toteutettu NRf-5340-kehitysalustalle käyttäen C-ohjelmointikieltä. Työssä hyödynnettiin Nordic-alustan valmiita Bluetooth-esimerkkejä, joiden avulla anturin data saatiin lähetettyä Raspberry Pi -laitteelle.

•	 **<ins>Data siirto</ins>**\
Tietokantaan
Datan siirrossa käytimme Python-ohjelmointikieltä, hyödyntäen Visual Studio Codea ja Googlen Colab-verkkopohjaista ohjelmointiympäristöä. Itse koodi ajettiin loppujen lopuksi Raspberry Pi -laitteella, joka vastaanotti anturidatan Bluetooth-yhteyden kautta. BLE-yhteys toteutettiin Bleak-kirjastolla, joka mahdollisti yhteyden Nordic NRF-5340-kehitysalustaan.
Datan tallennus toteutettiin Ubuntu Serverillä sijaitsevaan MySQL-tietokantaan MySQL Connector -kirjaston avulla. Tämä ratkaisu mahdollisti datan keskitetyn säilytyksen ja sen käytön myöhempää analysointia varten.
BLE-ilmoitukset vastaanotettiin jatkuvasti, ja neljän mittausarvon erät tallennettiin tietokantaan. Ohjelma myös tarkisti yhteyden aktiivisuuden ja keskeytti toiminnan, jos dataa ei saatu 30 sekuntiin, mikä varmisti yhteyden katkeamisen ongelma tilanteissa ja paransi ohjelman luotettavuutta.


•	**<ins>Datan ottaminen tietokannasta</ins>**\
Datan ottaminen tietokannasta toimii PHP:n ja Apache2 avulla minkä kautta saamme tehtyä rajapinnan minkä kautta tietokoneella voi ottaa yhteyden, saada datan ja muuntaa sen automaattisesti CSV tiedostoksi, joka on heti valmis K-means-algoritmin prosessointiin.  Vaihtoehtoinen koodi, jonka teimme, yhdisti suoraan MySQL tietokantaan, haki tarvittavan datan, teki CSV tiedoston ja laittoi datan K-means-algoritmiin suoraan.  Molempien ohjelmien haku koodi on kirjoitettu python ohjelmointi kieltä hyödyntäen. (kuva 3.)

 <img src="kuva3.png">
(KUVA. 3 tietokanta -> HTML rajapinta -> tietokone -> CSV tiedosto)\





•	**<ins>K-Algoritmi</ins>**\
Tarkoituksena oli hakea XYZ-data tietokannasta ja tallentaa se .CSV-muodossa (kuva 3). K-means-algoritmi loi kuusi satunnaista keskipistettä ja laski niiden etäisyydet XYZ-datan pisteisiin. Tämän jälkeen algoritmi päivitti keskipisteiden sijainnit ja toisti prosessin, kunnes parempia tuloksia ei enää voitu saavuttaa (kuva 4).
Lopulliset keskipisteet tallennettiin keskipiste.h-tiedostoon, jota käytettiin Nordic-kehitysalustalla jatkokäsittelyssä. Tämä mahdollisti datan hyödyntämisen tehokkaasti suoraan laitteistotason sovelluksissa.


•	**<ins>K-algoritmi kehitysalustalla.</ins>**\
Kun K-means-algoritmin tulokset oli vahvistettu ja tuotu keskipiste.h-tiedostoon, olimme valmiita toteuttamaan varsinaisen ohjelman. Toteutimme Nordic-kehitysalustalle ohjelman, joka hyödynsi algoritmin tuottamia keskipisteitä ja vertaili anturin antamia mittaustuloksia näihin viitearvoihin.
Vertailun tulokset syötettiin confusion matrixiin, jonka avulla pystyimme arvioimaan luokituksen tarkkuutta ja määrittämään, olivatko saadut tulokset oikeita. Tämä lähestymistapa mahdollisti algoritmin toiminnan varmistamisen ja parantamisen järjestelmän kehityksen aikana.
Lisäksi ohjelmaan lisättiin debuggausominaisuus, joka loi jokaista kuutta mahdollista asentoa kohden 100 arvottua asentoarvoa. Tämä ominaisuus oli tärkeä ennen oikean datan käsittelyä, sillä sen avulla pystyimme varmistamaan algoritmin vakauden ja tarkkuuden jo kehitysvaiheessa. Näin varmistimme, että ohjelma oli valmis käsittelemään todellista mittausdataa luotettavasti. Arvotut asento arvot perustuivat CSV datan keskiarvoihin.

 <img src="Kuva4.png"> 
(KUVA. 4 CSV data prosessoitu ja prosessoimaton) 	


# **Yhteenveto**  
Projektimme yhdistää sulautetut järjestelmät, koneoppisimen ja tietokanta hallinnan yhteen isoon kokonaisuuteen. Gy-61 anturi tuottaa datan, joka siirretään Nordic-kehitysalustalla Rasberry:lle ja siitä sitten Linux serverille MySQL tietokantaan. Tämän datan avulla opetamme K-algoritmin tunnistamaan anturin asennon. Lopulta kun algoritmi toimii, siirrämme sen Nordic-kehitysalustalle, mikä mahdollistaa laitteen itsenäisemmän toiminnan.
Tämä projekti on erinomaista jatkoa aikaisemmin opiskelluille Python koneoppi, IoT ja tietoliikenne kurssin jälkeen. Hyödynnämme aikaisemmin opittuja taitoja ja lisäämme projektin aikana Linux perusteet, Ubuntu serverin hallinnan ja yhdistämme aikaisemmin opitut taidot.


# **Linkkejä, joita hyödynsimme**

**<ins>Laitteisiin liittyviä tekniset dokumentit.</ins>**

•	https://www.electronicsdatasheets.com/datasheet56f13a20e34e248d34bd2ca6.pdf \
•	https://www.raspberrypi.com/documentation/computers/getting-started.html \
•	https://5.imimg.com/data5/SC/UG/MY-1833510/gy-61-adxl335-3-axis-accelerometer-module.pdf \
•	https://www.nordicsemi.com/Products/Development-hardware/nRF5340-DK \
•	https://docs.nordicsemi.com/bundle/ug_nrf5340_dk/page/UG/dk/intro.html 

**<ins>Ohjelmat.</ins>**

•	https://winscp.net/eng/index.php \
•	https://code.visualstudio.com \
•	https://colab.research.google.com \
•	https://github.com \
•	https://www.nordicsemi.com/Products/nRF5340/Development-Tools?lang=en#infotabs \
•	https://chatgpt.com \
•	https://app.diagrams.net \
•	https://www.w3schools.com \
•	https://stackoverflow.com \
•	https://www.geeksforgeeks.org/python-programming-language-tutorial 


**<ins>Kirjastot.</ins>**

•	 https://matplotlib.org \
•	 https://pandas.pydata.org \
•	 https://numpy.org \
•	 https://bleak.readthedocs.io/en/latest \
•	 https://github.com/hbldh/bleak \
•	https://dev.mysql.com/doc/connector-python/en 




