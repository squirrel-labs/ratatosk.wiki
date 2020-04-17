## Einführung
Das Spielprotokoll ist das Kommunikationsprotokoll zwischen dem [[Browser|Frontend]] und dem [[Rask-Server|Backend#rask-server]].
Das Protokoll läuft über [Websockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API/Writing_WebSocket_servers).
Websockets funktionieren über Datenpakete ("Data Frames" genannt). Datenpakete können partioniert über das Netzwerk geschickt werden. Für alle Datenpakete ist die Größe bekannt, was es überflüssig macht (im Gegensatz zu z.B. TCP), die größe eines Paketes im Protokoll mitzuschicken.

## Aufbau einer Nachricht
Eine Nachricht ist wie Folgt aufgebaut:

| Bits   | Name             | Beschreibung                                        |
|--------|------------------|-----------------------------------------------------|
| 8      | `opcode`         | die Art der geschickten Nachricht                   |
| *(16)* | `ext_opcode`     | Existiert nur, falls `opcode=255`                   |
|align 32| `payload`        | Die zu interpretirenden Daten                       |

### Strings
Strings seien im Protokoll folgendermaßen definiert:
Ein String ist ein Array aus Bytes mit dynamischer Länge. Für jedes Byte b gilt:
`char := b AND 127` und `continue := b AND 128`. Wobei `char` ein 7-bit ASCII-Character ist und `continue` kennzeichnet, ob das Byte b nicht das letzte Element des Arrays ist.

---

# Server to Client

## Opcodes

| Nummer | Name                                              |
|--------|---------------------------------------------------|
| 10     | `push-resource`                                   |
| 11     | `push-game-state`                                 |

### push-resource
##### Beschreibung
Diese Nachricht enthält eine Ressource, also zum Beispiel einen Texturatlas oder eine Animation.
##### Payloadinterpretation
| Bits   | Name             | Beschreibung                                        |
|--------|------------------|-----------------------------------------------------|
| 16     | `res_type`       | die Art der geschickten Ressource                   |
| 16     | `res_id`         | die globale ID der geschickten Ressource            |
| …      | `res_data`       | Die Ressourcen-Daten                                |

##### Resourcen-Art
| `res_type` | Name                |
|------------|---------------------|
| 2          | Texturenatlas       |
| 3          | Animation           |
| 4          | Sounddaten          |


### push-game-state
##### Beschreibung
Diese Nachricht enthält ein GameState, in diesem speicher der Server die wichtigsten Spielinformationen.
##### Payloadinterpretation
| Bits   | Name             | Beschreibung                                        |
|--------|------------------|-----------------------------------------------------|
| 32     | `other_player_x`       | x Position des Spielers                       |
| 32     | `other_player_y`       | y Position des Spielers                       |
| 32     | `other_player_status`  | bit maske mit relevanten informationen        |

---

# Client to Server

| Nummer | Name                                              |
|--------|---------------------------------------------------|
| 128    | `push-game-state`                                 |

### push-game-state
##### Beschreibung
Diese Nachricht enthält ein GameState, in diesem speicher der Client seine wichtigsten Spielinformationen.
##### Payloadinterpretation
| Bits   | Name             | Beschreibung                                        |
|--------|------------------|-----------------------------------------------------|
| 32     | `player_x`       | x Position des Spielers                             |
| 32     | `player_y`       | y Position des Spielers                             |
| 32     | `player_status`  | bit maske mit relevanten informationen              |



# Ressourcen
## Animation
Eine Animations-Ressource sei folgendermaßen aufgebaut (Integer seien auf **little endian** festgelegt):

| Bits   | Name               | Beschreibung                                                                         |
|--------|--------------------|--------------------------------------------------------------------------------------|
| 16     | `major_version`    | Der erste Teil der Versionsnummer (`major-version`.xx)                               |
| 16     | `minor_version`    | Der zweite Teil der Versionsnummer (yy.`minor-version`)                              |
| 16     | `subsprites_count` | Die Anzahl der Subsprites in dem Sprite                                              |
| String | `anim_id`          | Der Identifier der Animation                                                         |
| String | `subsprite_ids[]`  | Die Identifier für die Subsprites                                                    |
| …      | `frames[]`         | Ein Array aller Animations-Frames                                                    |

### Animations-Frame
Ein Animations-Frame (Element von `frames[]`) beschreibt den Zustand aller Subsprites innerhalb des Animations-Frames.
Ein Frame ist folgendermaßen aufgebaut:

| Bits                   | Name             | Beschreibung                                                           |
|------------------------|------------------|------------------------------------------------------------------------|
| 32 float               | `rate`           | Ein *f32*. Die Dauer des Animations-Frames ist `1/duration` Sekunden   |
| 128*`subsprites_count` | `subsprites[]`   | Ein Array aller Subsprites                                             |

### Subsprites
Ein Subsprite (Element von `subsprites[]`) ist ein Viereck, über das man eine Textur legt.
Es wird dargestellt über die Transformation eines Einheitsquadrates (also die Punkte (±1, ±1)).
Eine Transformation wird als 3x3 Transformationsmatrix dargestellt, jedoch abgespeckt abgespeichert.
Es sei `A` die Transformationsmatrix mit \
```math
    ( a   b   x )
A = ( c   d   y )
    ( 0   0   1 )
```
Die Matrix wird ermittelt durch die Werte `a`, `b`, `c`, `d`, `x` und `y`. \
Dabei sind `a`, `b`, `c` und `d` jeweils 16-bit fixed-point Zahlen im Intervall [-1, 1] \
und `x` und `y` sind 32-bit floating-point Zahlen. \
Eine Subsprite wird in folgender Form abgespeichert:

| Bits | Name |
|------|------|
| 16   | `a`  |
| 16   | `b`  |
| 16   | `c`  |
| 16   | `d`  |
| 32   | `x`  |
| 32   | `y`  |

Ein Subsprite braucht daher 128 Bits Speicher.