import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-not-granted', 'artifact': 'episode', 'type': 'comparison', 'story': 'Foldseek and Claude', 'quote': 'provisional filings are not granted patents'}


def check(ctx):
    return ctx.require('steinegger', r'provisional applications, which secure an early date but aren.t granted patents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
