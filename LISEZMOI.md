# Principe du jour — étiquette Hanshow 2,13" rouge

Chaque jour, un principe scientifique (texte court + schéma) s'affiche sur l'étiquette `THX_AD1AA3`
(Hanshow Stellar Pro-213R-N, firmware dene- stellar-L3N-etag v0.16.0), avec le niveau de pile en logo
(intérieur rouge sous 20 %). La LED d'état est éteinte à chaque envoi.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `envoyer.py` | Envoi quotidien par Bluetooth (seul fichier nécessaire avec `sortie/cartes/`) |
| `config.json` | Nom/adresse de l'étiquette et `date_debut` (jour où la carte n° 1 s'affiche) |
| `sortie/cartes/001.png … 365.png` | Les 365 cartes déjà rendues (sans pile) |
| `sortie/cartes.json` | Index : numéro, domaine, titre |
| `sortie/planches/` | Planches de relecture (12 cartes par image) |
| `sortie/envoi.log` | Journal des envois |
| `generer.py`, `rendu.py`, `schemas.py`, `c_*.py` | Génération des cartes (seulement pour les modifier) |

La carte du jour = `(aujourd'hui − date_debut) modulo 365 + 1`. Pour garder le même calendrier sur
les deux PC, `config.json` doit être identique.

## Commandes

```
python envoyer.py              # envoie la carte du jour
python envoyer.py --jour 42    # envoie la carte n° 42
python envoyer.py --test       # aperçu sans Bluetooth : sortie/aujourdhui.png
python envoyer.py --scan       # liste les étiquettes visibles
python generer.py              # régénère les 365 cartes après une modification
```

Conditions : étiquette à portée Bluetooth du PC (quelques mètres) et non connectée ailleurs (fermer
l'outil web dene- dans le navigateur). L'envoi stocke l'image dans la flash de l'étiquette : elle reste
affichée même après un changement de piles. Trois essais espacés de 20 s en cas d'échec.

## PC fixe Windows (planificateur de tâches)

Dans PowerShell (une seule fois) :

```powershell
$dossier = "A:\Projets\Étiquette e-ink\principe-du-jour"
$a = New-ScheduledTaskAction -Execute "C:\Users\Mathias\AppData\Local\Programs\Python\Python314\pythonw.exe" -Argument "`"$dossier\envoyer.py`"" -WorkingDirectory $dossier
$t = New-ScheduledTaskTrigger -Daily -At 07:00
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
Register-ScheduledTask -TaskName "Principe du jour" -Action $a -Trigger $t -Settings $s
```

`-StartWhenAvailable` rattrape l'envoi au prochain démarrage si le PC était éteint à 7 h.
Tester : `Start-ScheduledTask "Principe du jour"` puis lire `sortie\envoi.log`.
Supprimer : `Unregister-ScheduledTask "Principe du jour"`.

## Laptop Linux (minuteur systemd)

1. Copier le dossier (au minimum `envoyer.py`, `config.json`, `sortie/cartes/`) dans `~/Projets/principe-du-jour`.
2. `sudo apt install bluez python3-pip` puis `pip install --user bleak pillow`.
3. Créer `~/.config/systemd/user/principe-du-jour.service` :

```ini
[Unit]
Description=Principe du jour sur l'étiquette e-ink

[Service]
Type=oneshot
WorkingDirectory=%h/Projets/principe-du-jour
ExecStart=/usr/bin/python3 envoyer.py
```

4. Créer `~/.config/systemd/user/principe-du-jour.timer` :

```ini
[Unit]
Description=Principe du jour, chaque matin

[Timer]
OnCalendar=*-*-* 07:00
Persistent=true

[Install]
WantedBy=timers.target
```

5. `systemctl --user daemon-reload && systemctl --user enable --now principe-du-jour.timer`
   (`loginctl enable-linger $USER` pour qu'il tourne même sans session ouverte).
   Tester : `systemctl --user start principe-du-jour.service`, journal : `journalctl --user -u principe-du-jour`.

Variante cron (sans rattrapage si le laptop est éteint) : `crontab -e` puis
`0 7 * * * cd ~/Projets/principe-du-jour && python3 envoyer.py`.

Un seul PC programmé suffit (celui qui est à portée de l'étiquette) ; si les deux le sont, la même
carte est simplement renvoyée une seconde fois.

## Protocole (pour mémoire)

Caractéristique RxTx `0x1F1F` (service `0x1F10`), réponses en notifications :
`E3 00` LED éteinte · `E2 AB` modèle d'écran (2 = BWR213) · `E5 00 <modèle> <nb> <intervalle:2>`
préparation · `E5 01 <image> <plan> <décalage:2> <données>` morceaux · `E5 02 <CRC-32:4>` validation ·
`DF` enregistrer les réglages. Plans de 4000 octets (250 colonnes × 16 octets), colonnes de droite à
gauche, bit de poids fort en haut ; plan noir : 1 = blanc ; plan rouge : 1 = rouge ; CRC-32 standard
(zlib) sur le plan noir puis le plan rouge. Pile : caractéristique standard `0x2A19` (%), ou annonces
ATC1441 (service `0x181A`, octet 9).
