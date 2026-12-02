import unicodedata


def unique_nicknames(names: list[str]) -> list[str]:
    seen = set()
    result = []

    for name in names:
        normalized = unicodedata.normalize("NFC", name.strip().casefold())
        if normalized and normalized not in seen:
            seen.add(normalized)
            result.append(normalized)

    return result
names = [" УТКА ", "утка", "И\u0306ожик", "ЙОЖИК", " "]
print(unique_nicknames(names))
# ["утка", "йожик"]
print(unique_nicknames(["Straße", "STRASSE"]))
# ["strasse"]
