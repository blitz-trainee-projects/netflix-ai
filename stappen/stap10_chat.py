"""Stap 10.3: chat in het Run-venster met de filmadviseur die tools gebruikt. Typ 'stop' om te stoppen."""
from adviseur_tools import beantwoord


def main():
    messages = []  # gespreksgeheugen over meerdere vragen heen
    while True:
        vraag = input("Jij: ").strip()
        if vraag.lower() == "stop":
            break
        if not vraag:
            continue
        messages.append({"role": "user", "content": vraag})
        print(f"Adviseur: {beantwoord(messages)}\n")


if __name__ == "__main__":
    main()
