import random

MIN_ZAHL = 1
MAX_ZAHL = 100
MAX_VERSUCHE = 7


def spiele_runde(min_zahl: int = MIN_ZAHL, max_zahl: int = MAX_ZAHL, max_versuche: int = MAX_VERSUCHE) -> None:
    gesuchte_zahl = random.randint(min_zahl, max_zahl)

    print(f"Ich habe mir eine Zahl zwischen {min_zahl} und {max_zahl} ausgedacht.")
    print(f"Du hast {max_versuche} Versuche, sie zu erraten.\n")

    for versuch in range(1, max_versuche + 1):
        eingabe = input(f"Versuch {versuch}/{max_versuche} - Deine Zahl: ")

        try:
            geratene_zahl = int(eingabe)
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if geratene_zahl == gesuchte_zahl:
            print(f"Richtig! Die Zahl war {gesuchte_zahl}. Du hast {versuch} Versuch(e) gebraucht.")
            return
        elif geratene_zahl > gesuchte_zahl:
            print("Deine Zahl ist zu groß.\n")
        else:
            print("Deine Zahl ist zu klein.\n")

    print(f"Leider verloren! Die gesuchte Zahl war {gesuchte_zahl}.")


if __name__ == "__main__":
    spiele_runde()

# Optionale Aufgaben:
#
# 1) Strategie, um in 7 Versuchen sicher zu gewinnen:
#    Binaere Suche - immer die Mitte des noch moeglichen Bereichs raten
#    und den Bereich je nach Antwort ("zu gross"/"zu klein") halbieren.
#    Fuer 1..100 braucht man dafuer maximal ceil(log2(100)) = 7 Versuche,
#    also passt die binaere Suche genau zu den vorgegebenen 7 Versuchen.
#    Erster Tipp: 50, dann je nach Antwort 25 oder 75, usw.
#
# 2) Funktioniert das auch fuer 1..200?
#    Nein, nicht mit 7 Versuchen: ceil(log2(200)) = 8, d.h. die binaere
#    Suche braucht im schlechtesten Fall 8 Versuche. Damit es mit der
#    gleichen Strategie funktioniert, muesste entweder max_versuche auf 8
#    erhoeht werden, oder der Zahlenbereich auf maximal 128 (2^7) begrenzt
#    bleiben.
