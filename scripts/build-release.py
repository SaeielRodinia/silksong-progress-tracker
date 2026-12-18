#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""丝之歌进度跟踪器 · 发布打包脚本（零第三方依赖）

用法：
    python scripts/build-release.py [版本号]
    python scripts/build-release.py            # 版本号取自仓库根目录 VERSION 文件

产物（全部写入 dist/）：
    silksong-progress-tracker/        解压即用的目录
    silksong-progress-tracker.zip     分发给测试者的压缩包（固定时间戳，同环境同内容同哈希）
    SHA256SUMS.txt                  压缩包 SHA-256（供 `sha256sum -c` / `Get-FileHash` 校验）
    RELEASE_NOTES.md                Release 正文（含版本号与校验哈希，Pre-release 自动标注）

注意：压缩包文件名只用 ASCII —— GitHub Release 附件名不支持中文，会被折叠成 `-.zip`。
"""
from __future__ import annotations

import hashlib
import os
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PKG_NAME = "silksong-progress-tracker"
ZIP_NAME = PKG_NAME + ".zip"
DEFAULT_VERSION = "v0.1.0-beta.5"

# 打包进分发包的文件 / 目录（相对仓库根目录）
FILES = [
    "silksong-tracker.html",
    "collectable_locations.json",
]
DIRS = [
    "map_tiles",
    "boss_icons",
    "collect_icons",
    "equip_icons",
    "upgrade_icons",
]
GUIDE = ROOT / "docs" / "使用说明.md"
GUIDE_EN = ROOT / "docs" / "使用说明.en.md"

# 固定 zip 内时间戳，保证同一份内容多次构建得到相同 SHA-256
ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def fail(msg: str) -> None:
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_version() -> str:
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return sys.argv[1].strip()
    ver_file = ROOT / "VERSION"
    if ver_file.exists():
        v = ver_file.read_text(encoding="utf-8").strip()
        if v:
            return v
    return DEFAULT_VERSION


def preflight() -> None:
    for rel in FILES + DIRS + ["docs/使用说明.md", "LICENSE"]:
        if not (ROOT / rel).exists():
            fail(f"缺少文件: {rel}")
    for d in DIRS:
        if not any((ROOT / d).iterdir()):
            fail(f"资源目录为空: {d}")
    # 旧工具名不允许再出现在对外文件中
    old_word = "\u8ffd\u8e2a\u5668"  # 旧名称用词（用转义避免仓库内出现旧字样）
    bad_words = ["未收集物" + old_word, "进度" + old_word]
    for p in [ROOT / "silksong-tracker.html", GUIDE, ROOT / "docs" / "使用说明.md"]:
        text = p.read_text(encoding="utf-8", errors="ignore")
        for w in bad_words:
            if w in text:
                fail(f"{p.name} 仍含旧名称「{w}」")


def build_package_dir() -> Path:
    pkg = DIST / PKG_NAME
    if pkg.exists():
        shutil.rmtree(pkg)
    pkg.mkdir(parents=True)
    for rel in FILES:
        shutil.copy2(ROOT / rel, pkg / Path(rel).name)
    for d in DIRS:
        shutil.copytree(ROOT / d, pkg / d)
    shutil.copy2(GUIDE, pkg / "使用说明.md")
    guide_en = GUIDE_EN if GUIDE_EN.exists() else None
    if guide_en is not None:
        shutil.copy2(guide_en, pkg / "使用说明.en.md")
    return pkg


def build_zip(pkg: Path) -> Path:
    zip_path = DIST / ZIP_NAME
    if zip_path.exists():
        zip_path.unlink()
    files = sorted([p for p in pkg.rglob("*") if p.is_file()], key=lambda p: p.relative_to(pkg).as_posix())
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in files:
            rel = p.relative_to(pkg).as_posix()
            arc = f"{PKG_NAME}/{rel}"
            data = p.read_bytes()
            zi = zipfile.ZipInfo(arc, date_time=ZIP_DATE)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o644 & 0xFFFF) << 16
            z.writestr(zi, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return zip_path


def write_checksums(zip_path: Path) -> str:
    digest = sha256_file(zip_path)
    (DIST / "SHA256SUMS.txt").write_text(f"{digest}  {ZIP_NAME}\n", encoding="utf-8")
    return digest


def write_release_notes(version: str, digest: str) -> None:
    tpl_path = ROOT / "docs" / "RELEASE_NOTES_TEMPLATE.md"
    is_pre = "-" in version
    tpl = tpl_path.read_text(encoding="utf-8") if tpl_path.exists() else ""
    if not tpl:
        tpl = (
            "## 丝之歌进度跟踪器 {{VERSION}}\n\n"
            "{{PRERELEASE_LABEL}}\n\n"
            "- 压缩包：`{{ZIP_NAME}}`\n- SHA-256：`{{SHA256}}`\n"
        )
    notes = (
        tpl.replace("{{VERSION}}", version)
        .replace("{{ZIP_NAME}}", ZIP_NAME)
        .replace("{{SHA256}}", digest)
        .replace("{{PRERELEASE_LABEL}}", "> **测试版（Pre-release）**：功能与数据仍在验证中，欢迎通过 Issue / Discussions 反馈。" if is_pre else "> 稳定版。")
    )
    (DIST / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")


def main() -> None:
    version = resolve_version()
    preflight()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    pkg = build_package_dir()
    zip_path = build_zip(pkg)
    digest = write_checksums(zip_path)
    write_release_notes(version, digest)
    n_files = sum(1 for p in pkg.rglob("*") if p.is_file())
    print(f"版本: {version}")
    print(f"打包文件数: {n_files}")
    print(f"压缩包: {zip_path} ({zip_path.stat().st_size} bytes)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
