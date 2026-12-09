#!/usr/bin/env python3
"""Build requested report formats from one parsed document; publish only a complete build."""

from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from report_common import content_digest, content_files, load_records, local_path, nodes, prepare_document, read_json, sha256, write_json
from validate_report_project import validate


def typst_document(ast: dict) -> dict:
    document = deepcopy(ast)
    for node in nodes(document):
        if node.get("t") not in {"RawBlock", "RawInline"}:
            continue
        syntax, text = node["c"]
        if syntax in {"tex", "latex"}:
            if node["t"] == "RawBlock" and text.strip() == r"\newpage":
                node["c"] = ["typst", "#pagebreak(weak: true)"]
            else:
                raise ValueError(f"Typst cannot render raw TeX: {text[:80]!r}. Use portable Pandoc Markdown.")
    return document


def build(project: Path) -> dict:
    project = project.resolve()
    errors, warnings = validate(project)
    if errors:
        raise ValueError("preflight failed:\n" + "\n".join(errors))
    for warning in warnings:
        print(f"DRAFT LIMITATION: {warning}")
    config = read_json(project / "project.json")
    fingerprint = content_digest(project)
    records = load_records(project)
    ast, cited = prepare_document(project, config, records)
    if not ast["blocks"] or all(block.get("t") == "RawBlock" for block in ast["blocks"]):
        raise ValueError("cannot build an empty manuscript")
    output = project / "output"
    output.mkdir(exist_ok=True)
    version = subprocess.run(["pandoc", "--version"], text=True, encoding="utf-8", capture_output=True, check=True).stdout.splitlines()[0]
    engine = config.get("pdf_engine", "pdflatex") if "pdf" in config["formats"] else None
    pdf_renderer = {"engine": engine} if engine else None
    with tempfile.TemporaryDirectory(prefix="report_build_") as temporary:
        stage = Path(temporary)
        document = stage / "document.json"
        write_json(document, ast)
        pdf_document = document
        if engine == "typst":
            pdf_document = stage / "typst.json"
            write_json(pdf_document, typst_document(ast))
            try:
                renderer = subprocess.run(["typst", "--version"], text=True, encoding="utf-8", capture_output=True, check=True)
            except FileNotFoundError as exc:
                raise ValueError("Typst is required for pdf_engine typst; put typst on PATH.") from exc
            pdf_renderer["version"] = renderer.stdout.strip()
        logs = []
        for fmt in config["formats"]:
            destination = stage / f"report.{fmt}"
            source = pdf_document if fmt == "pdf" else document
            command = ["pandoc", str(source), "--from=json", "--standalone", f"--output={destination}"]
            # TeX defaults to English. Avoid requiring optional babel language
            # packs merely for an English locale; preserve locale in other formats.
            if config.get("lang") and (fmt != "pdf" or engine == "typst" or not config["lang"].startswith("en")):
                command.append(f"--metadata=lang:{config['lang']}")
            if fmt == "md":
                command.extend(["--to=gfm", "--wrap=none"])
            elif fmt == "pdf":
                command.extend([f"--pdf-engine={engine}", "--variable=fontsize:11pt"])
                header_field = "typst_header" if engine == "typst" else "pdf_header"
                if engine != "typst":
                    command.append("--variable=geometry:margin=0.8in")
                if config.get(header_field):
                    command.append(f"--include-in-header={local_path(project, config[header_field])}")
            elif fmt == "docx" and config.get("reference_doc"):
                command.append(f"--reference-doc={local_path(project, config['reference_doc'])}")
            result = subprocess.run(command, cwd=project, text=True, encoding="utf-8", capture_output=True)
            logs.append({"format": fmt, "returncode": result.returncode, "stderr": result.stderr})
            if result.returncode:
                raise RuntimeError(f"{fmt} build failed; previous outputs preserved:\n{result.stderr}")
            # Pandoc can silently omit missing images; do not release that build.
            if "Could not fetch resource" in result.stderr or "Could not find image" in result.stderr:
                raise RuntimeError(f"{fmt} resource warning; previous outputs preserved:\n{result.stderr}")
            if not destination.is_file() or not destination.stat().st_size:
                raise RuntimeError(f"{fmt} build produced no content")
        if fingerprint != content_digest(project):
            raise RuntimeError("project changed while building; outputs not published")
        # Only generated output paths are replaced, after every requested format succeeds.
        for fmt in config["formats"]:
            shutil.copy2(stage / f"report.{fmt}", output / f"report.{fmt}")
        shutil.copy2(document, output / "document.json")
        manifest = {
            "schema_version": 1, "status": "built", "content_digest": fingerprint,
            "inputs": content_files(project), "built_at": datetime.now(timezone.utc).isoformat(),
            "pandoc": version, "citations": cited, "logs": logs,
            "artifacts": {f"output/report.{fmt}": sha256(output / f"report.{fmt}") for fmt in config["formats"]},
            "toolchain": {name: sha256(Path(__file__).parent / name) for name in ("report_common.py", "build_report.py")},
        }
        if pdf_renderer:
            manifest["pdf_renderer"] = pdf_renderer
        write_json(output / "build.json", manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_directory", type=Path)
    args = parser.parse_args()
    try:
        result = build(args.project_directory)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"BUILD FAILED: {exc}")
        return 1
    print(json.dumps({"built": list(result["artifacts"]), "citations": len(result["citations"]), "content_digest": result["content_digest"]}, indent=2))
    print("Build completed. Review artifacts and record QA before release validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
