import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-vechen-handle', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'posting as @miu21590'}


def check(ctx):
    return ctx.require('silent', r'Built by vechen \(@miu21590\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
