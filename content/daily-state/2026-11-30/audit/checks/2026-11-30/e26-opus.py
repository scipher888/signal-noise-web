import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-opus', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega benchmarks', 'quote': 'using Claude Opus 5.5'}


def check(ctx):
    return ctx.require('bottega', r'Claude Opus 5\.5\b', r'333 against 332')


if __name__ == '__main__':
    run_cli(CLAIM, check)
