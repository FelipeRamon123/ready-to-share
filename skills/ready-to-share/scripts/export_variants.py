#!/usr/bin/env python3
"""Export portable Ready to Share skill variants from this single canonical source."""
from pathlib import Path
import argparse, zipfile

VARIANTS=("neutral","openai-skill","claude-cursor")
def export(root:Path, output:Path):
    # Deliberately scoped to this reviewed skill source; not a generic converter.
    if root.name!="ready-to-share" or not (root/"SKILL.md").is_file():
        raise ValueError("Expected the canonical ready-to-share skill directory")
    manifest=(root/"SKILL.md").read_text(encoding="utf-8")
    if not manifest.startswith("---\n") or manifest.count("\n---\n")<1:
        raise ValueError("Missing canonical frontmatter")
    header=manifest.split("\n---\n",1)[0]
    # Normalize only the exact host-specific flag emitted by this builder.
    if "disable-model-invocation:" in header:
        flag="\ndisable-model-invocation: true"
        if header.count(flag)!=1:
            raise ValueError("Unrecognized adapter metadata")
        manifest=manifest.replace(flag,"",1)
    output.mkdir(parents=True,exist_ok=False)
    source={}
    for directory in ("references","scripts","tests","evals","integrations"):
        p=root/directory
        for file in sorted(p.rglob("*")):
            if file.is_symlink():
                raise ValueError("Symlink not allowed in source")
            if file.is_file() and "__pycache__" not in file.parts and file.suffix!=".pyc":
                source[file.relative_to(root).as_posix()]=file.read_bytes()
    source["SKILL.md"]=manifest.encode()
    for name in ("README.md", "README.pt-BR.md", "README.es.md", "LICENSE"):
        source[name]=(root/name).read_bytes()
    paths=[]
    for variant in VARIANTS:
        files=dict(source)
        if variant=="openai-skill":
            files["agents/openai.yaml"]=source["integrations/openai.yaml"]
        if variant=="claude-cursor":
            front,body=manifest.split("\n---\n",1)
            files["SKILL.md"]=(front+"\ndisable-model-invocation: true\n---\n"+body).encode()
        dest=output/f"ready-to-share-{variant}.zip"
        with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED) as z:
            for name,content in sorted(files.items()):
                zi=zipfile.ZipInfo("ready-to-share/"+name,date_time=(2026,1,1,0,0,0))
                zi.compress_type=zipfile.ZIP_DEFLATED
                z.writestr(zi,content)
        paths.append(dest)
    return paths

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",required=True,type=Path,help="New, nonexisting output directory")
    args=p.parse_args()
    for path in export(Path(__file__).resolve().parents[1],args.output):
        print(path)
if __name__=="__main__":main()
