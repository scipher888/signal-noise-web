import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-opus-baseline', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': 'six percent for Opus 4'}


def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)', note='No supplied baseline for Opus 4.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
