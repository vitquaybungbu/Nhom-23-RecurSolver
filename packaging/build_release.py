"""Build an exact, clean v1.0.0 from the accepted main commit."""
from __future__ import annotations

import argparse
import hashlib
import io
from pathlib import Path, PurePosixPath
import subprocess
import zipfile


KIT = Path(__file__).resolve().parent
SOURCE = '123d6db3bd9a0beaa802e2b7cc2c3932ee612db4'
VERSION = 'v1.0.0'
NAME = 'RecurSolver_' + VERSION
REQUIRED = {'backend/app/main.py', 'backend/pyproject.toml', 'frontend/package.json',
            'frontend/package-lock.json', 'frontend/index.html', 'frontend/vite.config.ts',
            'frontend/tsconfig.json', 'lean4/lean-toolchain', 'lean4/lakefile.toml',
            'lean4/lake-manifest.json', 'lean4/Recursolver/LinearUniqueness.lean'}
BANNED = {'.git', '.venv', 'node_modules', '.lake', '__pycache__', 'dist', 'datasets',
          '.pytest_cache', '.ruff_cache', '.mypy_cache', '.hypothesis'}


def keep(name: str) -> bool:
    parts = PurePosixPath(name).parts
    if not parts or any(x in BANNED or x in ('..', '.') for x in parts):
        return False
    return (name.startswith(('backend/app/', 'frontend/src/', 'frontend/public/', 'lean4/'))
            or name in REQUIRED
            or name in {'README.md', 'backend/README.md', 'backend/check_solver.py',
                        'docs/validation/FIX07_MERGE_RESOLUTION.md'}
            or name.startswith('LICENSE'))


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(['git', '-C', str(repo), *args])


def build(repo: Path, out: Path) -> Path:
    actual = git(repo, 'rev-parse', '--verify', SOURCE + '^{commit}').decode().strip()
    if actual != SOURCE:
        raise ValueError('Expected exact accepted commit')
    source = git(repo, 'archive', '--format=zip', actual)
    out.mkdir(parents=True, exist_ok=True)
    dest = out / (NAME + '.zip')
    tmp = dest.with_suffix('.zip.tmp')
    with zipfile.ZipFile(io.BytesIO(source)) as src:
        names = {i.filename for i in src.infolist() if not i.is_dir() and keep(i.filename)}
        if missing := REQUIRED - names:
            raise ValueError('Missing required files: ' + ', '.join(sorted(missing)))
        with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for name in sorted(names):
                z.writestr(NAME + '/' + name, src.read(name))
            for name in ('INSTALL.bat', 'START.bat', 'INSTALL_LEAN.bat', 'HUONG_DAN.txt'):
                z.writestr(NAME + '/' + name, (KIT / name).read_bytes())
            z.writestr(NAME + '/VERSION', VERSION + '\n')
            z.writestr(NAME + '/RELEASE_SOURCE.txt', 'Source commit: ' + actual + '\n' +
                       'Packaging commit: ' + git(repo, 'rev-parse', 'HEAD').decode().strip() + '\n')
        with zipfile.ZipFile(tmp) as z:
            assert z.testzip() is None
            for name in names:
                assert z.read(NAME + '/' + name) == src.read(name), name
            print('Verified ZIP entries:', len(z.namelist()))
    tmp.replace(dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    dest.with_suffix('.zip.sha256').write_text(digest + '  ' + dest.name + '\n', encoding='ascii')
    print('Source:', actual)
    print('ZIP:', dest)
    print('SHA-256:', digest)
    return dest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=KIT.parent)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build(args.repo.resolve(), args.output.resolve())
