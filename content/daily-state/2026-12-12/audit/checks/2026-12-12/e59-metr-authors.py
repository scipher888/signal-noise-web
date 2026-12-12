import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-metr-authors', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR case studies', 'quote': "METR's new research note by Rowan Huang and Manish Shetty"}


def check(ctx):
    return ctx.require('metr', r'author\s*=\s*\{Rowan Huang, Manish Shetty\}', r'Research note: How do AI agents behave when facing human and AI adversaries\?', r'December 11, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
