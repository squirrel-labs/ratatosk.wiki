Das Backend teilt sich in mehrere Teile auf:
* [Lobby](games.kobert.dev)
* [Datenbank + WebAPI](games.kobert.dev/swagger)
* [Gameserver](#Rask-Server)
* [Game Engine](https://github.com/TrueDoctor/ratatosk/wiki/Gamelogik)

# Rask-Server
Der Server enthält in Kombinaton mit der Lobby eine abstrakte Spieleverwaltung. Das Rask Spiel ist als Modul integriert. Darin wir die Engine instanziert und das Spiel berechnet.

Jeder Client bekommt über das Datenbank-Backend ein Token Ausgestellt, welches ihn einer Gruppe zuteilt. Diese Information werden vom Server über das C# Datenbank-Backend abgefragt. 

# Game Engine

Das `game_engine` crate beinhaltet grundlegende Datenstrukturen und Funktionen für die Speillogik. Dazu zählen unter anderem Vektoren und Matrizen. Der Code enthält Dokumentationskommentare, sollte also relativ selbsterklärend sein. Mit `cargo doc --open --no-deps` kann die Dokumentation generiert und im Browser geöffnet werden.
