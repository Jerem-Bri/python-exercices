def convertir_note(texte):
    try:
        return float(texte.replace(",", "."))
    except ValueError:
        return None


def moyenne(valeurs):
    return sum(valeurs) / len(valeurs)


def mention(note):
    if note < 10:
        return "Insuffisant"
    if note < 12:
        return "Passable"
    if note < 14:
        return "Assez bien"
    if note < 16:
        return "Bien"
    else:
        return "Très bien"
