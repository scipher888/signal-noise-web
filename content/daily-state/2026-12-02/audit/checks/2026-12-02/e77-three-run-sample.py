import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-three-run-sample', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'a small three-run case'}


def check(ctx):
    return ctx.require('nmatt0', r'test case it completed in about half the time as Opus 4\.8\.\s*\(n=3\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
