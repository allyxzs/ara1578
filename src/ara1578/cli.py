
import json,sys
from .core import analyze,demo_input,chart_svg,DISCLAIMER
from .web import serve
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv);lang="en";rest=[];i=0
    while i<len(args):
        if args[i]=="--lang" and i+1<len(args): lang=args[i+1];i+=2
        else: rest.append(args[i]);i+=1
    cmd=rest[0] if rest else "demo"
    try:
        if cmd in ("--version","version"): print("ara1578 1.0.0")
        elif cmd=="demo":
            r=analyze(demo_input());print("ARA 1578 — Consumer Price Watch Rights (demo, 2026-12-18)")
            [print(l) for l in r["lines"]];print(DISCLAIMER.get(lang,DISCLAIMER["en"]))
        elif cmd=="check":
            if len(rest)<2: raise ValueError("usage: ara1578 check exemplo/receipt.json")
            with open(rest[1],encoding="utf-8") as f: data=json.load(f)
            print(json.dumps(analyze(data),ensure_ascii=False,indent=1))
        elif cmd=="grafico":
            svg=chart_svg(analyze(demo_input()))
            if len(rest)>1:
                with open(rest[1],"w",encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd=="serve": serve()
        else: raise ValueError(f"unknown command {cmd} (demo, check, grafico, serve, --version)")
    except Exception as e:
        print("error:",e,file=sys.stderr);return 1
    return 0
