## Einführung
Vielleicht kennt ihr ja das Spiel [Nidhogg](/TrueDoctor/ratatosk/wiki/Nidhogg). \
Dies ist ein kurzweiliges und sehr spaßiges Duellspiel.
Es hat allerdings einige Dinge, die uns nicht gefallen:
1. Das Projekt ist **nicht plattformunabhängig**
2. Tastatureingaben im lokalen Multiplayer werden durch zu viele gleichzeitig gedrückte **Tasten blockiert**
3. nicht alle möchten sich Spiele **kaufen**

#### Problem 1: *Plattformunabhängigkeit*
Um maximale Plattformunabhängigkeit bieten zu können wollen wir unser Spiel im **Web** bereitstellen, das bedeutet **alle** können dieses Spiel spielen solange sie einen kompatiblen Browser zur Verfügung haben und eine Verbindung zum Server herstellen können. \
**Szenario:** Ich schicke Freunden in der Vorlesung einen Hyperlink, während gerade die Tafel geputzt wird \> und wir spielen eine Runde Rask.

#### Problem 2: *Tastaturblockade*
Wir können natürlich keine Hardwareprobleme fixen, aber da nun alle problemlos über ihre eigenen Geräte spielen können, wird es auch keine Probleme mehr mit Tastaturblockaden geben.

#### Problem 3: *Kosten*
Der Quellcode und die Mitarbeit an diesem Projekt sind frei. Das Ziel dieses Projekts ist **nicht Geld** sonder Spaß. \
Es steht allen frei, sich auf eigene Verantwortung einen eigenen Rask-Server aufzusetzen und bereits gehostete Angebote wahrzunehmen.

## Implementationsdetails
Die Programmiersprache [Rust](https://doc.rust-lang.org/book/index.html) ist vor allem für seine low-cost abstractions und seine Sicherheit bekannt, daher wird Quellcode in Rust geschrieben, sowohl auf [Serverseite](https://github.com/TrueDoctor/ratatosk/wiki/Backend), als auch auf [Clientseite](https://github.com/TrueDoctor/ratatosk/wiki/Frontend). \
Um Rust auf dem Browser nutzen zu können und **maximale Performance** bereitstellen zu können nutzen wir die momentan leider noch nicht gut unterstützte [WebAssembly](https://developer.mozilla.org/en-US/docs/WebAssembly)-Technologie.

## Projektkoordinierung
Koordiniert wird das ganze über einen gemeinsamen **[:video_game: Discord Server :video_game:](https://discord.gg/eUFYnBM)**

## Grobe Projektaufteilung
|Design|Programmierung|
|-|-|
|[Gamedesign :memo:](/TrueDoctor/ratatosk/wiki/Gamedesign)     | [Frontend :space_invader:](/TrueDoctor/ratatosk/wiki/Frontend) |
|[Grafikdesign :person_fencing:](/TrueDoctor/ratatosk/wiki/Grafikdesign) |[Backend :file_cabinet:](/TrueDoctor/ratatosk/wiki/Backend) |
|[Animationen :film_strip:](/TrueDoctor/ratatosk/wiki/Animationen)   |[Gamelogik :gear:](/TrueDoctor/ratatosk/wiki/Gamelogik)| 
|[Sounddesign :headphones:](/TrueDoctor/ratatosk/wiki/Sounddesign)   ||
|[Leveldesign :european_castle:](/TrueDoctor/ratatosk/wiki/Leveldesign)    ||

## Kommunikation der einzelnen Systeme
![](https://github.com/TrueDoctor/ratatosk/blob/animation/animation/WikiRessources/Kommunikationsdiagramm.jpg)

## Anmutungskriterien
In der 3. Brainstorming-Session haben wir uns auf Adjektive geeinigt, mit denen wir unser Projekt beschreiben möchten. Wir haben uns auf folgende Begriffe geeinigt:

<table>
  <tr>
    <td><h1>Spaßig :smile:</h1></td>
    <td><h1>Schnell :zap:</h1></td>
    <td><h1>Bunt :art:</h1></td>
    <td><h1>Retro :space_invader:</h1></td>
  </tr>
</table>