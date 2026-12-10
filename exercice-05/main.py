from outils import convertir_note, moyenne, mention

notes_texte = ["12,5", "15", "abc", "9", "18,25"]

notes = []
nb_ignorees = 0
for texte in notes_texte:
    note = convertir_note(texte)
    if note is None:
        nb_ignorees += 1
    else:
        notes.append(note)

moyenne_notes = moyenne(notes)

print(f"Notes ignorées : {nb_ignorees}")
print(f"Moyenne : {round(moyenne_notes, 2)}")
print(f"Mention : {mention(moyenne_notes)}")
