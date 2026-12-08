import argparse
import json
from pathlib import Path

GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash", "less", "awk", "python3", "perl"}


def citeste_linii(cale):
    linii = []
    with open(cale, encoding="utf-8") as fisier:
        for linie in fisier:
            linie = linie.strip()
            if linie and not linie.startswith("#"):
                linii.append(linie)
    return linii


def nume(cale):
    return cale.rsplit("/", 1)[-1]


def suid_constatari(cale):
    rezultat = []
    for drum in sorted(set(citeste_linii(cale))):
        program = nume(drum)
        risc = "mare" if program in GTFO else "normal"
        rezultat.append({"cale": drum, "nume": program, "risc": risc})
    return rezultat


def sudo_constatari(cale):
    rezultat = []
    for linie in citeste_linii(cale):
        user, drept = linie.split(" : ", 1)
        risc = "mare" if "NOPASSWD" in drept else "normal"
        rezultat.append({"user": user.strip(), "drept": drept.strip(), "risc": risc})
    return rezultat


def cron_constatari(cale):
    rezultat = []
    for linie in citeste_linii(cale):
        campuri = linie.split(maxsplit=6)
        rezultat.append({"user": campuri[5], "comanda": campuri[6]})
    return rezultat


def enumereaza(folder):
    folder = Path(folder)
    return {
        "suid": suid_constatari(folder / "suid.txt"),
        "sudo": sudo_constatari(folder / "sudo.txt"),
        "cron": cron_constatari(folder / "crontab.txt"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("capturi")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    raport = enumereaza(args.capturi)
    if args.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return
    for categorie, lista in raport.items():
        mari = [item for item in lista if item.get("risc") == "mare"]
        print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")
    utilizatori = {item["user"] for item in raport["sudo"]} | {item["user"] for item in raport["cron"]}
    print("utilizatori implicati:", ", ".join(sorted(utilizatori)))
    with open("enum.json", "w", encoding="utf-8") as fisier:
        json.dump(raport, fisier, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
