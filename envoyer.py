"""Envoie la carte du jour à l'étiquette Hanshow (firmware dene- stellar-L3N-etag) par Bluetooth.

Choisit la carte selon la date (config.json : date_debut, puis une carte par jour, boucle sur 365),
lit la pile de l'étiquette, dessine le logo de pile sur sortie/cartes/NNN.png, éteint la LED d'état
et stocke l'image dans la flash de l'étiquette (elle reste affichée même après un redémarrage).

    python envoyer.py              envoie la carte du jour
    python envoyer.py --jour 42    envoie la carte n° 42
    python envoyer.py --test       n'envoie rien : écrit sortie/aujourdhui.png (aperçu avec pile)
    python envoyer.py --scan       liste les étiquettes visibles

Dépendances : Python 3.9+, Pillow, bleak (pip install pillow bleak). Aucune police nécessaire :
les cartes sont déjà rendues par generer.py.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import os
import sys

from PIL import Image, ImageDraw

ICI = os.path.dirname(os.path.abspath(__file__))
CARTES = os.path.join(ICI, "sortie", "cartes")
CONFIG = os.path.join(ICI, "config.json")
JOURNAL = os.path.join(ICI, "sortie", "envoi.log")
NB_CARTES = 365

W, H = 250, 122
BLANC, NOIR, ROUGE = 0, 1, 2

UUID_RXTX = "00001f1f-0000-1000-8000-00805f9b34fb"      # commandes du firmware (E3, E5…)
UUID_PILE = "00002a19-0000-1000-8000-00805f9b34fb"      # niveau de pile standard, en %
UUID_ATC = "0000181a-0000-1000-8000-00805f9b34fb"       # annonces au format ATC1441
PANEL_BWR213 = 2


# ---------------------------------------------------------------- configuration et journal
def config() -> dict:
    defaut = {"nom": "THX_AD1AA3", "adresse": None, "date_debut": dt.date.today().isoformat()}
    if os.path.exists(CONFIG):
        with open(CONFIG, encoding="utf-8") as f:
            defaut.update(json.load(f))
    else:
        with open(CONFIG, "w", encoding="utf-8") as f:
            json.dump(defaut, f, indent=2, ensure_ascii=False)
    return defaut


def journal(msg: str) -> None:
    ligne = f"{dt.datetime.now():%Y-%m-%d %H:%M:%S}  {msg}"
    if sys.stdout is not None:                  # None sous pythonw (tâche planifiée sans console)
        print(ligne)
    os.makedirs(os.path.dirname(JOURNAL), exist_ok=True)
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(ligne + "\n")


def numero_du_jour(cfg: dict, jour: dt.date | None = None) -> int:
    debut = dt.date.fromisoformat(cfg["date_debut"])
    return ((jour or dt.date.today()) - debut).days % NB_CARTES + 1


# ---------------------------------------------------------------- image
def batterie(d: ImageDraw.ImageDraw, x: int, y: int, pct: float) -> None:
    """Logo de pile 19×9 (identique à rendu.batterie) : remplissage proportionnel, rouge sous 20 %."""
    d.rectangle([x, y, x + 16, y + 8], outline=NOIR)
    d.rectangle([x + 17, y + 2, x + 18, y + 6], fill=NOIR)
    largeur = round(13 * max(0.0, min(1.0, pct / 100)))
    if largeur > 0:
        d.rectangle([x + 2, y + 2, x + 1 + largeur, y + 6], fill=ROUGE if pct < 20 else NOIR)


def carte(numero: int, pct: float | None) -> Image.Image:
    img = Image.open(os.path.join(CARTES, f"{numero:03d}.png")).convert("P")
    if img.size != (W, H):
        raise ValueError(f"carte {numero} : taille {img.size}")
    if pct is not None:
        batterie(ImageDraw.Draw(img), W - 22, 3, pct)
    return img


def plans(img: Image.Image) -> tuple[bytes, bytes]:
    """Plans noir et rouge au format du firmware : colonnes de droite à gauche, 128 lignes (16 octets)
    par colonne, bit de poids fort en haut. Plan noir : 1 = blanc ; plan rouge : 1 = rouge."""
    px = img.load()
    noir, rouge = bytearray(), bytearray()
    for x in range(W - 1, -1, -1):
        for y0 in range(0, 128, 8):
            bn = br = 0
            for y in range(y0, y0 + 8):
                v = px[x, y] if y < H else None
                bn = (bn << 1) | (1 if v is None or v == BLANC else 0)
                br = (br << 1) | (1 if v == ROUGE else 0)
            noir.append(bn)
            rouge.append(br)
    return bytes(noir), bytes(rouge)


def crc32(data: bytes, crc: int = 0) -> int:
    import zlib
    return zlib.crc32(data, crc) & 0xFFFFFFFF


# ---------------------------------------------------------------- Bluetooth
async def trouver(cfg: dict, delai: float = 30.0):
    from bleak import BleakScanner

    pile = {}

    def filtre(dev, adv):
        donnees = adv.service_data.get(UUID_ATC)
        if donnees and len(donnees) >= 10:
            pile[dev.address] = donnees[9]            # MAC(6) temp(2) hum(1) pile %(1) …
        if cfg.get("adresse"):
            return dev.address.upper() == cfg["adresse"].upper()
        return (dev.name or adv.local_name or "") == cfg["nom"]

    dev = await BleakScanner.find_device_by_filter(filtre, timeout=delai)
    return dev, (pile.get(dev.address) if dev else None)


async def envoyer(cfg: dict, numero: int) -> None:
    from bleak import BleakClient

    dev, pile_annonce = await trouver(cfg)
    if dev is None:
        raise RuntimeError(f"étiquette « {cfg['nom']} » introuvable (hors de portée ou déjà connectée ailleurs)")

    reponses: asyncio.Queue = asyncio.Queue()

    def notif(_, data: bytearray):
        reponses.put_nowait(bytes(data))

    async def commande(paquet: bytes, attendre: int | None = None, delai: float = 15.0) -> bytes | None:
        await client.write_gatt_char(UUID_RXTX, paquet, response=True)
        if attendre is None:
            return None
        fin = asyncio.get_running_loop().time() + delai
        while True:
            reste = fin - asyncio.get_running_loop().time()
            if reste <= 0:
                return None
            try:
                r = await asyncio.wait_for(reponses.get(), reste)
            except asyncio.TimeoutError:
                return None
            if len(r) >= 2 and r[0] == paquet[0] and r[1] == attendre:
                return r

    async with BleakClient(dev, timeout=30.0) as client:
        await client.start_notify(UUID_RXTX, notif)

        pct = None
        try:
            pct = (await client.read_gatt_char(UUID_PILE))[0]
        except Exception:
            pct = pile_annonce
        journal(f"connecté à {dev.address}, pile {pct if pct is not None else '?'} %")

        await commande(b"\xE3\x00")                    # LED d'état éteinte (réglage mémorisé)

        r = await commande(b"\xE2\xAB", 0xAB, 5)        # modèle d'écran utilisé
        modele = r[2] if r and len(r) >= 3 and r[2] else PANEL_BWR213

        img = carte(numero, pct)
        noir, rouge = plans(img)
        taille = len(noir)                              # 250 × 16 = 4000 octets par plan

        r = await commande(bytes([0xE5, 0x00, modele, 1, 0, 0]), 0x00)
        if not r or r[2] != 1:
            raise RuntimeError("préparation refusée" + (" : pile trop faible" if r and len(r) >= 4 and r[3] == 1 else ""))

        mtu = getattr(client, "mtu_size", 23) or 23
        bloc = max(16, min(240, mtu - 3 - 6))
        for plan, buf in enumerate((noir, rouge)):
            for off in range(0, taille, bloc):
                morceau = buf[off:off + bloc]
                if all(b == 0xFF for b in morceau):     # la flash effacée vaut déjà 0xFF
                    continue
                await client.write_gatt_char(
                    UUID_RXTX, bytes([0xE5, 0x01, 0, plan, off & 0xFF, off >> 8]) + morceau, response=True)
                while not reponses.empty():
                    r = reponses.get_nowait()
                    if r[:3] == b"\xE5\x01\x00":
                        raise RuntimeError(f"morceau refusé (plan {plan}, décalage {off})")

        crc = crc32(rouge, crc32(noir))
        r = await commande(b"\xE5\x02" + crc.to_bytes(4, "little"), 0x02, 30)
        if not r or r[2] != 1:
            raise RuntimeError("validation refusée" + (" (CRC)" if r and len(r) >= 4 and r[3] == 2 else ""))
        await commande(b"\xDF")                         # enregistre les réglages tout de suite
        journal(f"carte n° {numero} affichée (MTU {mtu}, blocs de {bloc} octets)")


async def scanner() -> None:
    from bleak import BleakScanner
    for dev, adv in (await BleakScanner.discover(timeout=10, return_adv=True)).values():
        nom = dev.name or adv.local_name or ""
        if nom.startswith(("THX", "ATC", "ESL")) or UUID_ATC in adv.service_data:
            print(f"{dev.address}  {nom}  RSSI {adv.rssi}")


def main() -> int:
    for flux in (sys.stdout, sys.stderr):
        if flux is not None and hasattr(flux, "reconfigure"):
            flux.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--jour", type=int, help="numéro de carte à envoyer (1 à 365)")
    ap.add_argument("--test", action="store_true", help="aperçu sans Bluetooth")
    ap.add_argument("--scan", action="store_true", help="lister les étiquettes visibles")
    ap.add_argument("--essais", type=int, default=3)
    a = ap.parse_args()

    if a.scan:
        asyncio.run(scanner())
        return 0
    cfg = config()
    numero = a.jour or numero_du_jour(cfg)
    if a.test:
        carte(numero, 15).convert("RGB").save(os.path.join(ICI, "sortie", "aujourdhui.png"))
        print(f"carte n° {numero} → sortie/aujourdhui.png")
        return 0
    for essai in range(1, a.essais + 1):
        try:
            asyncio.run(envoyer(cfg, numero))
            return 0
        except Exception as e:
            journal(f"essai {essai}/{a.essais} échoué : {type(e).__name__}: {e}")
            if essai < a.essais:
                import time
                time.sleep(20)
    return 1


if __name__ == "__main__":
    sys.exit(main())
