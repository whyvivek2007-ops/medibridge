const supportedLanguages = ["en", "te", "hi"];
const rtlLanguages = ["ar", "fa", "he", "ur"];
const translationCache = {};

function getBrowserLanguage() {
    const language = (navigator.language || "en").split("-")[0];
    return supportedLanguages.includes(language) ? language : "en";
}

function getInitialLanguage() {
    const storedLanguage = localStorage.getItem("medibridgeLanguage");
    if (supportedLanguages.includes(storedLanguage)) {
        return storedLanguage;
    }

    const serverLanguage = document.body.dataset.defaultLanguage;
    if (supportedLanguages.includes(serverLanguage)) {
        return serverLanguage;
    }

    return getBrowserLanguage();
}

async function loadTranslations(language) {
    if (!translationCache[language]) {
        const response = await fetch(`/static/i18n/${language}.json`);
        translationCache[language] = response.ok ? await response.json() : {};
    }

    if (!translationCache.en) {
        const response = await fetch("/static/i18n/en.json");
        translationCache.en = response.ok ? await response.json() : {};
    }

    return translationCache[language];
}

function lookup(translations, key) {
    return key.split(".").reduce((value, part) => {
        if (value && Object.prototype.hasOwnProperty.call(value, part)) {
            return value[part];
        }
        return undefined;
    }, translations);
}

function interpolate(text, element) {
    return text.replace(/\{([a-zA-Z0-9_]+)\}/g, (match, name) => {
        return element.dataset[`i18n${name.charAt(0).toUpperCase()}${name.slice(1)}`] || match;
    });
}

function translateKey(key, language, element) {
    const selectedText = lookup(translationCache[language] || {}, key);
    const fallbackText = lookup(translationCache.en || {}, key);
    const text = selectedText || fallbackText || key;
    return element ? interpolate(text, element) : text;
}

async function applyLanguage(language) {
    const selectedLanguage = supportedLanguages.includes(language) ? language : "en";
    await loadTranslations(selectedLanguage);

    document.documentElement.lang = selectedLanguage;
    document.documentElement.dir = rtlLanguages.includes(selectedLanguage) ? "rtl" : "ltr";
    localStorage.setItem("medibridgeLanguage", selectedLanguage);
    document.cookie = `medibridge_language=${selectedLanguage}; path=/; max-age=31536000; SameSite=Lax`;

    document.querySelectorAll("[data-i18n]").forEach((element) => {
        element.textContent = translateKey(element.dataset.i18n, selectedLanguage, element);
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
        element.placeholder = translateKey(element.dataset.i18nPlaceholder, selectedLanguage, element);
    });

    const switcher = document.getElementById("languageSwitcher");
    if (switcher) {
        switcher.value = selectedLanguage;
        switcher.setAttribute("aria-label", translateKey("nav.language", selectedLanguage));
    }
}

document.addEventListener("DOMContentLoaded", () => {
    const switcher = document.getElementById("languageSwitcher");
    const language = getInitialLanguage();

    applyLanguage(language);

    if (switcher) {
        switcher.addEventListener("change", (event) => {
            applyLanguage(event.target.value);
        });
    }
});

function copyToClipboard(text) {
    navigator.clipboard.writeText(text);
    const language = localStorage.getItem("medibridgeLanguage") || "en";
    alert(translateKey("messages.copied", language));
}
