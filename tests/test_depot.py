"""Contrôles du dépôt, sans ESPHome : python -m pytest tests"""
import pathlib
import re
import shutil
import subprocess

RACINE = pathlib.Path(__file__).resolve().parent.parent
YAML = (RACINE / "twizy-can.yaml").read_text(encoding="utf-8")
MOI = (RACINE / "mon-boitier.yaml").read_text(encoding="utf-8")
PAGE = (RACINE / "components/twizy_page/twizy-page.js").read_text(encoding="utf-8")
TEXTE = [p for p in RACINE.rglob("*") if p.is_file() and p.suffix in {".yaml", ".yml", ".md", ".js", ".svg", ".py"} and ".git" not in p.parts and ".esphome" not in p.parts]


def test_ecoute_seule_par_defaut():
    for t in (YAML, MOI):
        assert "\n  mode_du_bus: LISTENONLY\n" in t
        assert '\n  j_accepte_les_risques: "false"\n' in t
    assert "    mode: ${mode_du_bus}" in YAML


def test_chaque_envoi_est_verrouille():
    envois = [m.start() for m in re.finditer(r"send_data\(", YAML)]
    assert len(envois) == 4
    for p in envois:
        assert "${j_accepte_les_risques}" in YAML[max(0, p - 2600):p]
    libres = re.sub(r"\(\$\{j_accepte_les_risques\} && id\(commandes\)\.state\)", "", YAML)
    assert "id(commandes).state" not in libres


def test_rien_vers_le_controleur_moteur():
    adresses = set(re.findall(r"send_data\((0x[0-9A-Fa-f]+)", YAML))
    assert adresses <= {"0x155", "0x424", "0x79B"}, adresses


def test_mots_de_passe_dans_les_secrets():
    exemple = (RACINE / "secrets-exemple.yaml").read_text(encoding="utf-8")
    for nom in set(re.findall(r"!secret (\w+)", MOI)):
        assert re.search(rf"^{nom}: ", exemple, re.M), nom
    for ligne in re.findall(r"^\s*(?:password|key|ssid): (.+)$", MOI, re.M):
        assert ligne.startswith("!secret"), "mot de passe écrit en clair"
    assert not re.search(r"!secret|password:|key:", YAML), "rien de personnel dans le programme commun"
    assert not (RACINE / "secrets.yaml").exists() or ".git" not in {p.name for p in RACINE.iterdir()} or "secrets.yaml" in (RACINE / ".gitignore").read_text()


def test_la_page_connait_les_entites():
    noms, domaine = set(), ""
    for ligne in YAML.splitlines():
        if m := re.match(r"(\w+):$", ligne):
            domaine = m[1]
        if m := re.match(r'    name: "(.+)"', ligne):
            noms.add(f"{domaine}/{m[1]}")
    for x in re.findall(r'"((?:sensor|binary_sensor|text_sensor|number|select|button|switch)/[^"]+)"', PAGE):
        assert x in noms, x


def test_page_sans_internet():
    assert not re.findall(r"https?://(?!www\.w3\.org)", PAGE)


def test_aucune_donnee_personnelle():
    for p in TEXTE:
        t = p.read_text(encoding="utf-8")
        mails = [m for m in re.findall(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", t) if m != "noreply@github.com" and not m.endswith("@users.noreply.github.com")]
        assert not mails, (p.name, "adresse e-mail")
        assert not re.search(r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b", t), (p.name, "adresse MAC")
        ips = set(re.findall(r"\b(?:192\.168|10\.\d+|172\.(?:1[6-9]|2\d|3[01]))\.\d+\.\d+\b", t)) - {"192.168.4.1"}   # adresse du hotspot, la même partout
        assert not ips, (p.name, "adresse privée")
    if shutil.which("git") and (RACINE / ".git").exists():
        r = subprocess.run(["git", "log", "--format=%ae%n%ce"], cwd=RACINE, capture_output=True, text=True)
        for e in set(r.stdout.split()):
            assert e.endswith("@users.noreply.github.com") or e == "noreply@github.com", "envoi signé avec une adresse non masquée"


def test_mentions_des_autres_projets():
    t = (RACINE / "NOTICE.md").read_text(encoding="utf-8")
    for auteur in ("Open Vehicles", "Michael Balzer", "Ian Murphy", "Permission is hereby granted", "Pictogrammers"):
        assert auteur in t, auteur
    assert "Apache License" in (RACINE / "LICENSES/Apache-2.0.txt").read_text(encoding="utf-8")


def test_version_et_liens():
    version = re.search(r'\n    version: "([\d.]+)"', YAML)[1]
    assert f"## {version}" in (RACINE / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.findall(r"\n +ref: v([\d.]+)", YAML) == re.findall(r"\n +ref: v([\d.]+)", MOI) == [version], "programme, page et petit fichier : même version"
    for guide in ("README.md", "README.en.md"):
        t = (RACINE / guide).read_text(encoding="utf-8")
        for lien in re.findall(r'(?:\]\(|src=")(?!https?:|#)([^)"]+)', t):
            assert (RACINE / lien).exists(), (guide, lien)
