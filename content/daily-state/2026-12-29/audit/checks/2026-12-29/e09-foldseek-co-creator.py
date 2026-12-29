import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-foldseek-co-creator', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'co-creator of Foldseek'}


def check(ctx):
    return ctx.require('steinegger', r'Steinegger is one of the developers of Foldseek')


if __name__ == '__main__':
    run_cli(CLAIM, check)
