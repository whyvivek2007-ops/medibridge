import json
from functools import lru_cache
from pathlib import Path

from flask import current_app, request

DEFAULT_LANGUAGE = "en"
SUPPORTED_LANGUAGES = ("en", "te", "hi")
AVAILABLE_LANGUAGE_FILES = ("en", "te", "hi", "ta", "kn")
RTL_LANGUAGES = {"ar", "fa", "he", "ur"}


def _translation_dir():
    return Path(current_app.root_path) / "static" / "i18n"


@lru_cache(maxsize=None)
def _load_language(app_root, language):
    path = Path(app_root) / "static" / "i18n" / f"{language}.json"
    if not path.exists():
        return {}

    with path.open(encoding="utf-8") as translation_file:
        return json.load(translation_file)


def get_locale():
    stored_language = request.cookies.get("medibridge_language")
    if stored_language in SUPPORTED_LANGUAGES:
        return stored_language

    browser_language = request.accept_languages.best_match(SUPPORTED_LANGUAGES)
    return browser_language or DEFAULT_LANGUAGE


def _lookup(translations, key):
    value = translations
    for part in key.split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return value if isinstance(value, str) else None


def translate(key, language=None, **kwargs):
    selected_language = language or get_locale()
    app_root = current_app.root_path

    value = _lookup(_load_language(app_root, selected_language), key)
    if value is None and selected_language != DEFAULT_LANGUAGE:
        value = _lookup(_load_language(app_root, DEFAULT_LANGUAGE), key)

    text = value or key
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, ValueError):
            return text
    return text
