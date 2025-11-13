Cserjés Fanni Dalma (MVP6TJ)

Feladat leírása
A program egy grafikus szójáték, amelyben a felhasználó az A, B, C és D betűk segítségével állíthat össze egy maximum 8 karakteres szót.
A játék Turtle grafikus felületen működik.

A játék elemei:
- Kattintható gombok: A, B, C, D betűk, Mentés, Kilépés
- A megnyomott betűk kirajzolódnak a vásznon
- A program alul jelzi a karakterek számát
- A „Mentés” gombbal a megadott szó elmenthető egy szöveges fájlba, időbélyeggel együtt
- A „Kilépés” gomb bezárja a programot

A mentett fájl neve: `csfd_eddigi_szavak.txt`

Minden mentés új sort ad hozzá, amely tartalmazza:
- a mentés dátumát és időpontját (év, hónap, nap, óra, perc)
- a felépített szót

Modulok és függvények

main.py
- A program indító modulja.
- Betölti az alkalmazást és elindítja a Turtle eseménykezelőt.

CSFD_app.py
- A program fő logikáját tartalmazza.
- Osztály: CSFDWriter
  - Felelős az ablak, gombok és események kezeléséért.
  - Főbb metódusai:
    - draw_button(x, y, w, h, label) – gomb rajzolása
    - csfd_on_click(x, y) – kattintás kezelése
    - csfd_press_letter(ch) – betű kirajzolása
    - csfd_save_word() – menti a szót .txt fájlba
    - update_status() – képernyő szöveges frissítése

CSFD_betuk.py
- A betűk kirajzolását tartalmazó saját modul.
- Függvények:
  - csfd_draw_A(pen, x, y)
  - csfd_draw_B(pen, x, y)
  - csfd_draw_C(pen, x, y)
  - csfd_draw_D(pen, x, y)
- Ezeket a függvényeket a CSFD_app.py hívja meg a rajzoláshoz.

Saját elemek

Típus           Név                   Leírás
Saját osztály   CSFDWriter            A grafikus játék logikáját kezeli
Saját függvény  csfd_draw_A()         Saját függvény, a betűk kirajzolására
Saját modul     CSFD_betuk.py         A betűrajzolási logika külön fájlban
Saját függvény  csfd_save_word()      Szó mentése .txt fájlba időbélyeggel

Használt modulok

Tanult modul:
- turtle – grafikus rajzolás és eseménykezelés

Internetről keresett / bemutatandó modul:
- datetime – a mentési időpont rögzítése
- os – fájlkezeléshez használt modul

Saját modul:
- CSFD_betuk – a betűk rajzolásához használt saját modul