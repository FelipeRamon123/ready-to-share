#!/usr/bin/env python3
"""Read-only, bounded scan of a staging tree or ZIP; findings are private."""
from __future__ import annotations
import argparse, json, re, stat, sys, zipfile
from pathlib import Path, PurePosixPath

MAX_FILE = 16 * 1024 * 1024
MAX_TOTAL = 256 * 1024 * 1024
MAX_FILES = 10000
TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".xml", ".svg", ".html", ".htm", ".css", ".js", ".ts", ".tsx", ".jsx", ".py", ".sh", ".sql", ".csv", ".env", ".example", ".lock", ".go", ".rs", ".java", ".c", ".h", ".cs", ".rb", ".php"}
SECRET = [
 ("private-key", re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
 ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{24,}|github_pat_[A-Za-z0-9_]{25,})\b")),
 ("api-token", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{18,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{15,})\b")),
 ("credential-url", re.compile(r"https?://[^/\s:@]+:[^/\s@]+@")),
]
REVIEW = [
 ("account-resource-id", re.compile(r"\b(?:page_|libfile_|automation_|plugins_|splugrel_|file_)[a-z0-9]{28,}\b", re.I)),
 ("account-specific-link", re.compile(r"https?://chatgpt\.com/(?:space/|library[?/]|c/|scheduled/automation/|dots\?)", re.I)),
 ("local-absolute-path", re.compile(r"(?:\b[A-Za-z]:[\\/](?:Users|Documents|OneDrive)[\\/]|/(?:Users|home)/[^/\s]+/)", re.I)),
 ("private-host", re.compile(r"https?://(?:localhost|127\.0\.0\.1|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+)(?:[:/]|$)", re.I)),
 ("embedded-history", re.compile(r"\b(?:cop-history|conversation_history|chat_history|prompt_history)\b", re.I)),
 ("email-address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z]{2,}\b", re.I)),
]
ASSIGN = re.compile(r"""(?i)(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*[:=]\s*["']([^"'\r\n]{8,})["']""")
PLACEHOLDER = re.compile(r"(?i)^(?:<[^>]+>|\$\{[^}]+\}|your[-_ ].*|example[-_ ].*|replace[-_ ].*|dummy[-_ ].*|placeholder.*|changeme|REDACTED)$")

def safe_name(name):
    path = PurePosixPath(name)
    return bool(name) and not name.startswith(("/", "\\")) and "\\" not in name and not re.match(r"^[A-Za-z]:", name) and ".." not in path.parts

def scan(target: Path, profile: str = "zip", deny: tuple[str, ...] = ()) -> dict:
    findings, count, scanned, review, size = [], 0, 0, 0, 0
    def flag(level, reason, path, line=None):
        item = {"severity": level, "rule": reason, "file": path}
        if line is not None:
            item["line"] = line
        if item not in findings:
            findings.append(item)
    def process(name, n, read):
        nonlocal count, scanned, review, size
        count += 1
        if count > MAX_FILES:
            flag("block", "file-count-limit", name); return False
        if not safe_name(name):
            flag("block", "unsafe-path", name); return True
        p = PurePosixPath(name)
        if ".git" in p.parts:
            flag("block", "git-history-in-distributable", name); return True
        if p.name == ".env" or (p.name.startswith(".env.") and not p.name.endswith((".example", ".sample", ".template"))):
            flag("block", "environment-file", name)
        if p.name in {"id_rsa", "id_ed25519", ".netrc", "credentials.json"}:
            flag("block", "credential-file", name)
        for term in deny:
            if term.casefold() in name.casefold():
                flag("block", "owner-denylist-in-path", name)
        size += n
        if n > MAX_FILE or size > MAX_TOTAL:
            flag("review", "scan-size-limit", name); review += 1
            return True
        if p.suffix.lower() not in TEXT_EXT and p.name not in {"LICENSE","NOTICE","Dockerfile","Makefile","README","AGENTS.md",".gitignore",".dockerignore"}:
            flag("review", "binary-or-unknown-format", name); review += 1
            return True
        try:
            data = read().decode("utf-8")
        except (UnicodeError, OSError, RuntimeError, ValueError):
            flag("review", "unreadable-or-nonutf8", name); review += 1
            return True
        scanned += 1
        for lineno, line in enumerate(data.splitlines(), 1):
            for rule, rx in SECRET:
                if rx.search(line):
                    flag("block",rule,name,lineno)
            for match in ASSIGN.finditer(line):
                if not PLACEHOLDER.fullmatch(match.group(1)):
                    flag("review","credential-like-assignment",name,lineno)
            for rule, rx in REVIEW:
                if rx.search(line):
                    flag("review",rule,name,lineno)
            if deny and any(x.casefold() in line.casefold() for x in deny):
                flag("block","owner-denylist-in-content",name,lineno)
        return True
    if target.is_symlink():
        flag("block","symlink",target.name)
    elif target.is_file() and zipfile.is_zipfile(target):
        with zipfile.ZipFile(target) as z:
            seen = set()
            for info in z.infolist():
                name = info.filename
                if not safe_name(name):
                    flag("block","unsafe-archive-path",name); continue
                if name in seen:
                    flag("block","duplicate-archive-path",name); continue
                seen.add(name)
                if stat.S_ISLNK(info.external_attr >> 16):
                    flag("block","archive-symlink",name); continue
                if info.is_dir(): continue
                if info.flag_bits & 1:
                    flag("review","encrypted-archive-member",name); continue
                if not process(name,info.file_size,lambda i=info:z.read(i)): break
    elif target.is_dir():
        for p in sorted(target.rglob("*")):
            name = p.relative_to(target).as_posix()
            if p.is_symlink():
                flag("block","symlink",name); continue
            if p.is_file() and not process(name,p.stat().st_size,p.read_bytes): break
    else:
        flag("block","unsupported-input",target.name)
    return {"profile":profile,"files_considered":count,"text_scanned":scanned,"unscanned":review,
            "bytes_considered":size,"findings":findings,
            "result":"blocked" if any(f["severity"]=="block" for f in findings) else ("review" if findings else "no-pattern-matches"),
            "limitation":"Pattern scan only. Review binary assets, history, encoded data, rights, prompt debt, architecture and behavior separately."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target",type=Path)
    parser.add_argument("--profile",choices=("zip","github"),required=True)
    parser.add_argument("--denylist",type=Path,help="Private UTF-8 list, one literal per line. Kept outside staging.")
    args=parser.parse_args()
    try:
        deny=tuple(x.strip() for x in args.denylist.read_text(encoding="utf-8").splitlines() if x.strip()) if args.denylist else ()
        if args.denylist and args.target.is_dir() and args.denylist.resolve().is_relative_to(args.target.resolve()):
            parser.error("Keep the denylist outside the candidate.")
        result=scan(args.target,args.profile,deny)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 2 if result["result"]=="blocked" else 1 if result["result"]=="review" else 0
    except (OSError, zipfile.BadZipFile, ValueError) as e:
        print(json.dumps({"result":"blocked","error_type":type(e).__name__}),file=sys.stderr)
        return 2
if __name__=="__main__":
    sys.exit(main())
