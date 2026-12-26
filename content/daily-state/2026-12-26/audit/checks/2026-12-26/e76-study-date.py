import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-study-date', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'December eighteenth'}


def check(ctx):
    return ctx.require('multi', r'18th Dec 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
