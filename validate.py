#!/usr/bin/env python3
"""wdd: citation coverage checker. No network."""
import re,sys
def check(text):
 sents=[s for s in re.split(r"[。！？\n]",text) if len(s.strip())>4 and "文档未提及" not in s and "引用" not in s]
 cited=[s for s in sents if re.search(r"\[\d+\]",s)]
 return {"sentences":len(sents),"cited":len(cited),"coverage":round(len(cited)/len(sents),3) if sents else 1.0,"uncited": [s.strip() for s in sents if s not in cited]}
if __name__=="__main__":
 import json; print(json.dumps(check(sys.stdin.read()),ensure_ascii=False,indent=2))
