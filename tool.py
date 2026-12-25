"""Produce a UTC incident timeline from an authorized CSV event export."""
import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

FIELDS=("timestamp","source","event","reference")
def normalize(rows):
    events=[]
    for index,row in enumerate(rows, start=2):
        try:
            t=datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
            if t.tzinfo is None or not row["source"].strip() or not row["event"].strip():
                raise ValueError()
            events.append((t.astimezone(timezone.utc),index,{k:(row.get(k) or "").strip() for k in FIELDS[1:]}))
        except (ValueError,KeyError,TypeError,AttributeError):
            raise ValueError(f"invalid timeline row {index}; use a timestamp with timezone") from None
    return [{"timestamp":t.isoformat(),**r} for t,_,r in sorted(events,key=lambda x:(x[0],x[1]))]

def markdown(events):
    def cell(x):
        return x.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace("|","&#124;").replace("\r"," ").replace("\n"," ")
    return "\n".join(["| UTC timestamp | Source | Event | Evidence reference |",
                       "|---|---|---|---|"]+["| "+" | ".join(cell(e[k]) for k in FIELDS)+" |" for e in events])

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("events")
    p.add_argument("--format",choices=["json","markdown"],default="json"); a=p.parse_args()
    try:
        with Path(a.events).open(encoding="utf-8",newline="") as f: events=normalize(csv.DictReader(f))
        print(markdown(events) if a.format=="markdown" else json.dumps(events,indent=2))
    except (OSError,ValueError) as e: p.exit(2,f"error: {e}\n")
if __name__=="__main__": main()
