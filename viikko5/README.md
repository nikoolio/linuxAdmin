# Viikko 5: LLM Chatbotin asennus

Asennetaan chatbot ja tallennetaan lähetetyt viestit tietokantaan.

Tiedot ladataan, kun sivu ladataan uudelleen.
Viestit on sidottu sessioihin, joten uusi sessio tyhjentää chatin.

Actions-välilehdestä voi tarkistaa, että onnistuneet testit päästävät deployhin ja epäonnistunut test estää deployn.

Voit tarkistaa PALVELIN_IP/viikko5/health viimeisimmän SHA:n ja verrata sitä viimeisen commitin SHA:han.

LLM ja tietokanta ajetaan lokaalisti palvelimella ja Flask ohjaa ne oikein näkymään selaimessa.

Repon deploy-kansiosta löytyvät viikko5.service ja nginx:n asetustiedosto.

Sovelluspalvelu suoritetaan omalla Linux-käyttäjällä viikko5 ja ryhmällä viikko5. Käyttäjällä on sovelluksen suorittamiseen tarvittavat oikeudet. 

deploy-käyttäjä on erillinen käyttöönottotili, eikä sovelluspalvelu pyöri sen tunnuksilla.

Mariadb:hen loin käyttäjän chatbot localhostiin ja annoin sille ainoastaan insert- ja select-oikeudet, jotta botti voi tallentaa tietokantaan ja hakea tietokannasta viestihistorian.

MariaDB [(none)]> show grants for 'chatbot'@'localhost';

+----------------------------------------------------------------------------------------------------------------+

| Grants for chatbot@localhost                                                                                   |

+----------------------------------------------------------------------------------------------------------------+

| GRANT USAGE ON *.* TO `chatbot`@`localhost` IDENTIFIED BY PASSWORD XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX         |

| GRANT SELECT, INSERT ON `chat`.`messages` TO `chatbot`@`localhost`                                             |

+----------------------------------------------------------------------------------------------------------------+

tämä osoittaa, että tilillä on oikeus vain tiettyyn tauluun tietyssä kannassa, ei kaikkiin kantoihin ja tauluihin.



Ympäristötiedosto sijaitsee polussa /etc/viikko5/viikko5.env. Sen omistaja on root ja ryhmä viikko5; oikeudet ovat 640 (rw-r-----). Näin vain root ja viikko5-ryhmän jäsenet voivat lukea tiedoston, eikä ryhmällä ole kirjoitusoikeutta.
