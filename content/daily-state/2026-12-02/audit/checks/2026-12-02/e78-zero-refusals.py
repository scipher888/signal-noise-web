import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-zero-refusals', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'logged zero refusals on a separate private set'}


def check(ctx):
    return ctx.require('nmatt0', r'simple unscientific test case.*Opus 4\.8', r'In my larger private benchmark set, Ergo did extremely well and had ZERO refusals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
