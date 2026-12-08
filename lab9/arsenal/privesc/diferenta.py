import argparse
from pathlib import Path

from arsenal.privesc.enum import GTFO, citeste_linii, nume


def cai(fisier):
    return set(citeste_linii(fisier))


def cai_noi(acum, baza):
    return acum - baza


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("capturi", type=Path, nargs="?", default=Path(__file__).parent / "start")
    folder = parser.parse_args().capturi
    baza = cai(folder / "baza_suid.txt")
    acum = cai(folder / "suid.txt")
    noi = cai_noi(acum, baza)
    risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
    periculoase = [c for c in sorted(noi) if risc[nume(c)] == "mare"]
    print("baza:", len(baza), " acum:", len(acum))
    print(len(noi), "SUID noi fata de sistemul curat")
    for cale in sorted(noi):
        print(" ", cale)
    print("periculoase NOI:", periculoase)


if __name__ == "__main__":
    main()
