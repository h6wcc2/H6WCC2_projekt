Kisvasút – README - H6WCC2 - Keresztes Dávid

Leírás
Ez a program egy egyszerű, grafikus, interaktív vasútmodell játék, amelyben egy vonat mozgása vezérelhető.

Funkciók
Induláskor bekéri a játékos nevét.
Minden névbevitel a program indításának dátumával és időpontjával együtt elmentésre kerül a vonatnevek.txt fájlba (a futtatás mappájában).
Minden korábban játszott név/időpont automatikusan betöltődik a program indításakor


Kezelőfelület

Fent 3 kör alakú "fény" pötty – zöld, kék, piros – ezek automata üzemmódban egymás után váltakoznak.
Középen a körpálya, rajta a piros vonat, mely folyamatosan haladhat körbe.
Alul 3 gomb:

Indulás - A vonat megy körbe amíg le nem állítjuk
10mp játék - A vonat 10 mp-ig megy és a ledek felváltva villognak
állj - Megállítja bármelyik programot
Legalul a név-időpont lista – minden játékos név/időpont. Tudjuk ki használta ha véletlen elromlik valami. 


Használat
Indítsd el a programot.
Felugró ablakban add meg a neved, majd nyomj Entert vagy OK-t.
A neved megjelenik a a körpálya alatt és bekerül a lista aljára, valamint a vonatnevek.txt fájlba.

Választhatsz a három gomb közül:

Indulááás(csak a vonat) 
10mp játék (fényanimációval 10mp-ig)
Állj (megszakítás, gombok újra aktívak)

A névlista minden futtatáskor bővül és újra betöltődik, így nyomon követhető, ki mikor játszott.
Szükséges fájlok
vonatnevek.txt – automatikusan létrejön, ha nem létezik, tartalmazza a név-időpont párokat.