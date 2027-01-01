"""Contrôle ou compile mon-boitier.yaml comme chez une autre personne, avec de faux mots de passe. N'installe rien.
python tests/compile.py ferme|ouvert [config|compile]   (ferme : écoute seule ; ouvert : envoi d'ordres)

L'adresse GitHub du dépôt est remplacée, pour cet essai seulement, par une copie locale portant le numéro de version :
ce sont donc les fichiers présents ici qui sont essayés, même avant leur publication."""
import base64
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
ADRESSE = "https://github.com/JVmaisGpeur/twizy-can-esphome"
nom = sys.argv[1]
action = sys.argv[2] if len(sys.argv) > 2 else "config"
mode, accord = {"ferme": ("LISTENONLY", "false"), "ouvert": ("NORMAL", "true")}[nom]
d = pathlib.Path(os.environ.get("DOSSIER_ESSAI", RACINE / ".esphome" / "essai")) / nom


def efface(chemin):
    def force(f, p, _):   # fichiers git en lecture seule sous Windows
        os.chmod(p, stat.S_IWRITE)
        f(p)
    if chemin.exists():
        shutil.rmtree(chemin, onexc=force)


d.mkdir(parents=True, exist_ok=True)
for cache in ("depot", ".esphome/packages", ".esphome/external_components"):   # toujours les fichiers du moment
    efface(d / cache)
depot = d / "depot"
shutil.copytree(RACINE, depot, ignore=shutil.ignore_patterns(".git", ".esphome", "__pycache__", ".pytest_cache", "secrets.yaml"))
y = (RACINE / "mon-boitier.yaml").read_text(encoding="utf-8")
version = re.search(r"ref: (v[\d.]+)", y)[1]
for ordre in (["init", "-q"], ["add", "-A"], ["-c", "user.name=essai", "-c", "user.email=essai@localhost", "commit", "-q", "-m", "essai"], ["tag", version]):
    subprocess.run(["git", *ordre], cwd=depot, check=True)

for a, b in (("  mode_du_bus: LISTENONLY\n", f"  mode_du_bus: {mode}\n"), ('  j_accepte_les_risques: "false"\n', f'  j_accepte_les_risques: "{accord}"\n')):
    assert y.count(a) == 1
    y = y.replace(a, b)
(d / "mon-boitier.yaml").write_text(y, encoding="utf-8")
cle = base64.b64encode(os.urandom(32)).decode()
(d / "secrets.yaml").write_text(f'wifi_ssid: "Essai"\nwifi_password: "essai-essai"\ntwizy_cle_api: "{cle}"\ntwizy_mot_de_passe_hotspot: "essai-essai-1"\ntwizy_mot_de_passe_page: "essai-essai-2"\n', encoding="utf-8")
env = {**os.environ, "PYTHONUTF8": "1", "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"url.{depot.as_uri()}.insteadOf", "GIT_CONFIG_VALUE_0": ADRESSE}
sys.exit(subprocess.run([sys.executable, "-m", "esphome", action, "mon-boitier.yaml"], cwd=d, env=env).returncode)
