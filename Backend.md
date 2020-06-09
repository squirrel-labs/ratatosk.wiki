Das Backend teilt sich in mehrere Teile auf:
* [Lobby](https://games.kobert.dev)
* [Datenbank + WebAPI](https://games.kobert.dev/swagger)
* [Gameserver](#Rask-Server)
* [[Game Engine|Gamelogik]]

# Rask-Server
Der Server enthält in Kombinaton mit der Lobby eine abstrakte Spieleverwaltung. Das Rask Spiel ist als Modul integriert. Darin wir die Engine instanziert und das Spiel berechnet.

Jeder Client bekommt über das Datenbank-Backend ein Token Ausgestellt, welches ihn einer Gruppe zuteilt. Diese Information werden vom Server über das C# Datenbank-Backend abgefragt. 

![Websocket Server](https://cdn.discordapp.com/attachments/605548019332546560/619965565175595058/Server-sequenz.png)

# Game Engine

Das `game_engine` crate beinhaltet grundlegende Datenstrukturen und Funktionen für die Speillogik. Dazu zählen unter anderem Vektoren und Matrizen. Der Code enthält Dokumentationskommentare, sollte also relativ selbsterklärend sein. Mit `cargo doc --open --no-deps` kann die Dokumentation generiert und im Browser geöffnet werden.

## Erblicke ebenfalls
* Das [[Spielprotokoll|Spielprotokoll]]