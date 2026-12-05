#!/usr/bin/env python3
"""Read R004 by exact QDNA_ID/parent ID or source video ID; --raw includes sampled rows; no render claims."""
import argparse,json,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("id");p.add_argument("--root",default=str(Path(__file__).resolve().parent));p.add_argument("--raw",action="store_true");args=p.parse_args()
r=Path(args.root);index=json.loads((r/"QUANTITATIVE_REGISTRY.json").read_text())["index"]
matches=[x for x in index if args.id in [x["QDNA_ID"],x["parent"],x["video_id"]]]
if not matches:raise SystemExit("No matching ID")
for m in matches:
 d=next(x for x in json.loads((r/m["file"]).read_text())["entries"] if x["QDNA_ID"]==m["QDNA_ID"])
 if args.raw:
  with zipfile.ZipFile(r/"SOURCE_SERIES.zip") as z:
   s=json.loads(z.read("series/"+m["video_id"]+".json"))
  a,b=d["MEASUREMENTS"]["actual_sample_span_s"]
  d["RAW_MEASURED_WINDOW"]=[x for x in s["samples"] if a<=x["t"]<=b]
 print(json.dumps(d,ensure_ascii=False,indent=2))
