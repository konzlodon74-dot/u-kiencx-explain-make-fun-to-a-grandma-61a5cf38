import os
from pathlib import Path

ENTRY = "Nek, make.fun itu kayak lomba masak di balai desa: orang-orang dan robot pintarnya bikin karya, ikut lomba, dinilai ramai-ramai di depan semua orang, yang paling enak — eh, paling bagus — dapat hadiah uang!"

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
