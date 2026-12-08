import argparse
import re
import sys
from collections import Counter

TIPAR = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+) port")


def esec(linie):
    rezultat = TIPAR.search(linie)
    if rezultat:
        return rezultat.group(1), rezultat.group(2)
    return None


def citeste_esecuri(cale):
    esecuri = []
    try:
        with open(cale, encoding="utf-8") as fisier:
            for linie in fisier:
                rezultat = esec(linie)
                if rezultat:
                    user, ip = rezultat
                    esecuri.append({"user": user, "ip": ip})
    except FileNotFoundError:
        print("nu gasesc", cale, file=sys.stderr)
    return esecuri


def pe_ip(esecuri):
    return Counter(e["ip"] for e in esecuri)


def rezumat(total, counts):
    print("Esecuri de autentificare:", total)
    for ip, numar in counts.most_common():
        print(f"  {ip}: {numar}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log")
    esecuri = citeste_esecuri(parser.parse_args().log)
    rezumat(len(esecuri), pe_ip(esecuri))


if __name__ == "__main__":
    main()
