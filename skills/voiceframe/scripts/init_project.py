#!/usr/bin/env python3
"""Copy the bundled starter to a new directory without overwriting files."""
import argparse
import os
import shutil
from datetime import date
from pathlib import Path


def projects_dir():
    return Path.home() / ('Videos' if os.name == 'nt' else 'Movies') / 'voiceframe' / 'projects'


def project_path(value):
    """Resolve names in the workspace and honor explicit paths."""
    if os.name == 'nt' and Path(value).drive and not Path(value).is_absolute():
        raise argparse.ArgumentTypeError('Use a full drive path, for example D:/Videos/demo')
    if not value.strip() or value in ('.', '..'):
        raise argparse.ArgumentTypeError('Choose a project name or an explicit path')
    if Path(value).name == value and not value.startswith("~"):
        return projects_dir() / value
    return Path(value).expanduser()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination', type=project_path,
                   help=f'Project name under {projects_dir()}, or an explicit path')
    p.add_argument('--adapter', choices=['hyperframes'], help='Optional application-specific starter')
    p.add_argument('--style', choices=['tech-suspense'], help='Optional storytelling and sound preset')
    a = p.parse_args()
    source = Path(__file__).resolve().parents[1] / 'assets/project'
    if os.path.lexists(a.destination):
        p.error('Destination exists; choose a new directory')
    if a.destination.parent == projects_dir():
        workspace = a.destination.parent.parent
        workspace.mkdir(mode=0o700, parents=True, exist_ok=True)
        for folder in (workspace / 'exports', workspace / 'shared' / 'video-assets'):
            folder.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, a.destination)
    readme = f'# {a.destination.name}\n\n创建日期 {date.today().isoformat()}\n'
    if a.style:
        preset = source.parent / 'styles' / a.style
        shutil.copytree(preset, a.destination, dirs_exist_ok=True)
        guide = source.parents[1] / 'references' / (a.style + '.md')
        (a.destination / 'STYLE.md').write_text(guide.read_text(encoding='utf-8').replace(
            'tech-suspense.jpg', 'style-reference.jpg'), encoding='utf-8')
        shutil.copyfile(guide.with_suffix('.jpg'), a.destination / 'style-reference.jpg')
        command = 'py -3 -X utf8' if os.name == 'nt' else 'python3'
        readme += ('\n先读 [风格指南](STYLE.md)。修改 SCRIPT.md 后，运行 '
                   f'`{command} preview.py`，打开 preview.html 试听节奏。\n')
    (a.destination / 'README.md').write_text(readme, encoding='utf-8')
    if a.adapter:
        adapter = source.parent / 'adapters' / a.adapter
        shutil.copytree(adapter, a.destination, dirs_exist_ok=True)
    print(a.destination.resolve())


if __name__ == '__main__':
    main()
