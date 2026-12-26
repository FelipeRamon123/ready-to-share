#!/usr/bin/env python3
"""Create/verify a release lock: exact path, size, SHA-256, optional pinned revision."""
from __future__ import annotations
import argparse, hashlib, json, stat, sys, zipfile
from pathlib import Path, PurePosixPath
SCHEMA="ready-to-share-release-lock/1"
MAX_ENTRIES=10000
MAX_BYTES=1024*1024*1024

def path_ok(n):
    p=PurePosixPath(n)
    return bool(n) and not n.startswith(("/", "\\")) and "\\" not in n and ".." not in p.parts and not (len(n)>1 and n[1]==":") and ".git" not in p.parts

def inventory(source:Path):
    if source.is_symlink():raise ValueError("source symlink")
    records={};total=0
    def add(n,size,opener):
        nonlocal total
        if not path_ok(n) or n in records:raise ValueError("unsafe or duplicate member")
        total+=size
        if len(records)>=MAX_ENTRIES or total>MAX_BYTES:raise ValueError("inventory bound exceeded")
        h=hashlib.sha256();observed=0
        with opener() as f:
            while chunk:=f.read(1024*1024):
                observed+=len(chunk)
                if observed>size or observed>MAX_BYTES:raise ValueError("size mismatch")
                h.update(chunk)
        if observed!=size:raise ValueError("size mismatch")
        records[n]={"path":n,"size":size,"sha256":h.hexdigest()}
    if source.is_file() and zipfile.is_zipfile(source):
        with zipfile.ZipFile(source) as z:
            seen=set()
            for i in z.infolist():
                if not path_ok(i.filename) or i.filename in seen:raise ValueError("unsafe archive path")
                seen.add(i.filename)
                if stat.S_ISLNK(i.external_attr>>16) or i.flag_bits&1:raise ValueError("symlink or encrypted member")
                if not i.is_dir(): add(i.filename,i.file_size,lambda i=i:z.open(i))
    elif source.is_dir():
        for f in sorted(source.rglob("*")):
            if f.is_symlink():raise ValueError("symlink")
            if f.is_file():
                add(f.relative_to(source).as_posix(),f.stat().st_size,lambda f=f:f.open("rb"))
    else:raise ValueError("expected dir or zip")
    return [records[n] for n in sorted(records)]

def build(source,version,revision=None):
    if not version.strip():raise ValueError("version required")
    # source_revision is provided by caller only after validating the real source.
    return {"schema":SCHEMA,"release_version":version,"source_revision":revision,"files":inventory(source)}

def verify(source,lock):
    if lock.get("schema")!=SCHEMA or not isinstance(lock.get("files"),list) or not lock.get("release_version"):raise ValueError("invalid lock")
    expected={}
    for r in lock["files"]:
        if not isinstance(r,dict) or set(r)!= {"path","size","sha256"} or not path_ok(r["path"]) or r["path"] in expected or not isinstance(r["size"],int) or r["size"]<0 or not isinstance(r["sha256"],str) or len(r["sha256"])!=64 or any(c not in "0123456789abcdef" for c in r["sha256"]):
            raise ValueError("invalid lock entry")
        expected[r["path"]]=r
    observed={r["path"]:r for r in inventory(source)}
    missing=sorted(expected.keys()-observed.keys());extra=sorted(observed.keys()-expected.keys())
    changed=sorted(n for n in expected.keys()&observed.keys() if expected[n]!=observed[n])
    return {"match":not(missing or extra or changed),"missing":missing,"extra":extra,"changed":changed,"verified_files":len(expected),"release_version":lock["release_version"],"source_revision":lock.get("source_revision")}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="action",required=True)
    c=sub.add_parser("create");c.add_argument("source",type=Path);c.add_argument("--output",type=Path,required=True);c.add_argument("--version",required=True);c.add_argument("--source-revision")
    v=sub.add_parser("verify");v.add_argument("source",type=Path);v.add_argument("--lock",type=Path,required=True)
    a=p.parse_args()
    try:
        if a.action=="create":
            if a.source.is_dir() and a.output.resolve().is_relative_to(a.source.resolve()):
                raise ValueError("lock must live outside source")
            lock=build(a.source,a.version,a.source_revision)
            with a.output.open("x",encoding="utf-8") as f:json.dump(lock,f,ensure_ascii=False,indent=2);f.write("\n")
            print(json.dumps({"created":True,"files":len(lock["files"]),"version":a.version}))
            return 0
        r=verify(a.source,json.loads(a.lock.read_text(encoding="utf-8")))
        print(json.dumps(r,ensure_ascii=False,indent=2));return 0 if r["match"] else 1
    except (OSError,ValueError,TypeError,KeyError,zipfile.BadZipFile) as ex:
        print(json.dumps({"error":type(ex).__name__,"detail":str(ex) if isinstance(ex,ValueError) else "check paths or archive"}),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
