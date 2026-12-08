import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        for folder in CAI_SUSPECTE:
            if folder.lower() in self.cale.lower():
                return True
        return False


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        return self.id in SUSPECTE_ID or self.nivel == "critical"


def procese_din_json(cale):
    with open(cale, encoding="utf-8") as fisier:
        return [Proces(**date) for date in json.load(fisier)]


def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as fisier:
        return [Eveniment(**date) for date in json.load(fisier)]


@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        return cls(procese_din_json(cale))

    def __len__(self):
        return len(self.procese)

    def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        grupe = {}
        for p in self.procese:
            grupe.setdefault(p.user, []).append(p.nume)
        return grupe


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("capturi", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    inventar = Inventar.din_json(args.capturi / "procese.json")
    evenimente = evenimente_din_json(args.capturi / "evenimente.json")
    suspecte = inventar.suspecte()
    alarme = [e for e in evenimente if e.e_suspect()]

    if args.json:
        raport = {
            "procese_suspecte": [asdict(p) for p in suspecte],
            "evenimente_alarma": [asdict(e) for e in alarme],
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
    else:
        print(f"Procese: {len(inventar)} | suspecte: {len(suspecte)}")
        for p in suspecte:
            print(f"  [{p.pid}] {p.nume} ({p.user}) {p.cale}")
        print(f"Evenimente: {len(evenimente)} | alarma: {len(alarme)}")
        for e in alarme:
            print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()
