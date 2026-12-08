"""Create an offline, aggregate cardiovascular cohort report from the supplied CSVs."""
import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABELS = [["Under 40","40–49","50–59","60–69","70+"],
          ["Below 18.5","18.5–24.9","25–29.9","30–34.9","35+"],
          ["Code 1","Code 2"],["Code 1","Code 2","Code 3"],["No","Yes"],["No","Yes"]]
NAMES = ["Age","BMI","Gender code","Cholesterol code","Smoking","Alcohol"]

def read_rows(path, delimiter=","):
    result = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter=delimiter):
            key = int(row["id"])
            if key in result:
                raise ValueError("Duplicate participant ID")
            result[key] = row
    return result

def number(row,key):
    try:
        val=float(row[key])
        return val if math.isfinite(val) else None
    except (KeyError,TypeError,ValueError):
        return None

def within(val,lo,hi):
    return val is not None and lo <= val <= hi

def band(val,cuts):
    return sum(val>=c for c in cuts)

def category(val,allowed):
    return allowed.index(val) if val in allowed else -1

def analyse(base_path, alcohol_path):
    base=read_rows(base_path)
    alcohol=read_rows(alcohol_path,";")
    audit=Counter({k:0 for k in ["invalid_age","invalid_bmi","invalid_bp","unknown_gender","unknown_cholesterol","unknown_smoking","unknown_alcohol"]})
    cells=defaultdict(lambda:[0,0,0,0,0,0,0,[0]*4,[0]*4,[0]*5])
    for key,row in base.items():
        age,h,w,hi,lo,sex,chol,smoke=[number(row,k) for k in ["age","height","weight","ap_hi","ap_lo","gender","cholesterol","smoke"]]
        age=age/365.25 if age is not None else None
        bmi=w/(h/100)**2 if within(h,100,220) and within(w,25,250) else None
        okage=within(age,18,100); okbmi=within(bmi,10,80)
        okbp=within(hi,70,250) and within(lo,40,150) and hi>lo
        g=category(sex,[1,2]); ch=category(chol,[1,2,3]); sm=category(smoke,[0,1]); al=category(number(alcohol.get(key,{}),"alco"),[0,1])
        a=band(age,[40,50,60,70]) if okage else -1
        b=band(bmi,[18.5,25,30,35]) if okbmi else -1
        for k,flag in zip(("invalid_age","invalid_bmi","invalid_bp","unknown_gender","unknown_cholesterol","unknown_smoking","unknown_alcohol"),[not okage,not okbmi,not okbp,g<0,ch<0,sm<0,al<0]):
            audit[k]+=int(flag)
        c=cells[(a,b,g,ch,sm,al)]
        c[0]+=1
        if okbp:
            c[1]+=1; c[2]+=int(hi>=140 or lo>=90); c[3]+=hi; c[4]+=lo
            c[7][band(hi,[120,140,160])]+=1
            c[8][band(lo,[80,90,100])]+=1
        if okbmi:
            c[5]+=1; c[6]+=bmi; c[9][b]+=1
    return {"audit":{"base_rows":len(base),"alcohol_rows":len(alcohol),"matched_ids":len(base.keys()&alcohol.keys()),"base_only_ids":len(base.keys()-alcohol.keys()),"alcohol_only_ids":len(alcohol.keys()-base.keys()),**audit},
            "cells":[[list(k),v] for k,v in sorted(cells.items())],"labels":LABELS,"names":NAMES}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=ROOT/"Data")
    p.add_argument("--output",type=Path,default=ROOT/"results")
    args=p.parse_args()
    r=analyse(args.data/"cardio_base.csv",args.data/"cardio_alco.csv")
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"summary.json").write_text(json.dumps(r["audit"],indent=2))
    template=(ROOT/"report.html").read_text(encoding="utf-8")
    (args.output/"cardiovascular.html").write_text(template.replace("__DATA__",json.dumps(r,separators=(",",":"))),encoding="utf-8")
    print("AUDIT "+json.dumps(r["audit"],sort_keys=True))
if __name__=="__main__":
    main()
