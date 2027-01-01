"""Ajoute la page du boîtier au programme, sans fichier à déposer à la main.

La page est lue au moment de la compilation, puis enregistrée dans le boîtier : elle marche ensuite sans internet.
"""
from pathlib import Path

import esphome.config_validation as cv
import esphome.final_validate as fv

CODEOWNERS = ["@JVmaisGpeur"]
DEPENDENCIES = ["web_server"]

CONFIG_SCHEMA = cv.Schema({})


def _final_validate(config):
    fv.full_config.get()["web_server"]["js_include"] = Path(__file__).resolve().parent / "twizy-page.js"
    return config


FINAL_VALIDATE_SCHEMA = _final_validate


async def to_code(config):
    """Rien à faire ici : web_server enregistre la page."""
