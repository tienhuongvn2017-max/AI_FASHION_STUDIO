from pathlib import Path, PurePosixPath
import zipfile, hashlib, json, re, stat, shutil
root=Path.cwd()
report=[]
def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
modules={"V1.6.0_B014","R002_FACE_FIRST_INSTANT_HOOK","R004_QUANTITATIVE_DNA","R005_COMMON_DNA"}
for archive in sorted(Path("IMPORT").glob("*.zip")):
    stem=archive.stem
    if re.fullmatch(r"CHARACTERS\d*",stem): base=Path("CHARACTERS"); aliases={"CHARACTERS",stem}
    elif stem in modules: base=Path("MOTION_ENGINE")/stem; aliases={stem}
    else:
        report.append({"archive":archive.name,"status":"unknown_archive"}); continue
    with zipfile.ZipFile(archive) as z:
        if sum(i.file_size for i in z.infolist())>2_000_000_000: raise ValueError("archive too large")
        for i in z.infolist():
            if i.is_dir(): continue
            p=PurePosixPath(i.filename)
            if p.is_absolute() or ".." in p.parts or "\\" in i.filename or any(":" in x for x in p.parts) or stat.S_ISLNK(i.external_attr>>16):
                report.append({"archive":archive.name,"member":i.filename,"status":"unsafe_path"}); continue
            parts=list(p.parts)
            while parts and (parts[0] in aliases or parts[0] in {"AI_FASHION_STUDIO","MOTION_ENGINE"}): parts.pop(0)
            if not parts or any(x.startswith(".") or x=="__MACOSX" for x in parts): continue
            if parts[-1].lower().endswith(".zip"):
                report.append({"archive":archive.name,"member":i.filename,"status":"nested_zip_retained_in_original"}); continue
            if i.file_size>95*1024*1024:
                report.append({"archive":archive.name,"member":i.filename,"status":"too_large"}); continue
            dest=base.joinpath(*parts)
            if not dest.resolve().is_relative_to((root/base).resolve()) or dest.is_symlink(): raise ValueError("unsafe destination")
            with z.open(i) as src:
                data=src.read()
            sha=hashlib.sha256(data).hexdigest()
            item={"archive":archive.name,"member":i.filename,"path":str(dest),"bytes":len(data),"sha256":sha}
            if dest.exists():
                item["status"]="identical" if dest.is_file() and digest(dest)==sha else "conflict_preserved"
            else:
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
                if digest(dest)!=sha: raise ValueError("checksum mismatch")
                item["status"]="imported"
            report.append(item)
Path("MIGRATION").mkdir(exist_ok=True)
Path("MIGRATION/zip_import_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
from collections import Counter
print(Counter(x["status"] for x in report))
