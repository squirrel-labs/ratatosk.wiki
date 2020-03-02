Begin 18:00
Anwesende: Max, Jan, Dennis
Protokoll: Dennis

# TOP 0: Berichte
Max:
* nix package management "hat nix gemacht"
* issues abgearbeitet
* Member auf public setzen

Jan:
* Javascript überarbeiten
* atomic load store  in mem modul statt inline
* refactor des codes um atomic wait, notify_send zu nutzen
* atomic funktionen nicht ordentlich spezifisiert
* websocket müssen im frontend neu implementiert werden
* protokoll muss weiter überarbeitet werden
* idealerweise websocket.send_message() in den wasm code verschieben

Dennis:
* Wiki bot hat Dennis nicht gemacht, wird vlt gefixt
* Wir haben jetzt Drone CI (Wir haben eine Drohne)
    * Dafür haben wir ein eigenes Repo
    * Ist Docker-basiert
    * Clippy da drauf? Wie machen wir formatting? Auto-formatting?
* Neue GitHub Organisation
* Animationen werden nicht vorgerendert, sondern als Positions- und Rotationseigenschaften über das Netzwerk geschickt
* cargo make sollte vlt überarbeitet werden

Github organisation

# TOP 1: frontend infrastructure
![Lustiges Diagramm](https://cdn.discordapp.com/attachments/602864661884436481/684115567363227703/20200302_190038.jpg)
* Diagram wurde erstellt

# TOP 2: Zukunft
* Jan pr bearbeiten
* Es wurde über das Ressourcenmanagement gesprochen, siehe Diagramm
![Lustiges Diagramm 2](https://cdn.discordapp.com/attachments/602864661884436481/684115459792175132/20200302_195700.jpg)

Ende 20:10