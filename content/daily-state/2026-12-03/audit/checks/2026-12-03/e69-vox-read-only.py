import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-vox-read-only', 'artifact': 'episode', 'type': 'attribution', 'story': 'Vox audit prompt', 'quote': 'Developer Vox shared a read-only prompt for Claude Code'}


def check(ctx):
    return ctx.require('voxyz_ai', r'Paste this into Claude Code', r'\bRead-only\.', r'AFFILIATION NOTE \(scan\): Independent developer')


if __name__ == '__main__':
    run_cli(CLAIM, check)
