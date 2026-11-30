import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-opus-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': 'sixty-one dollars versus seventy-nine dollars'}


def check(ctx):
    return ctx.require('bottega', r'Claude Opus 5\.5', r'\$60\.88 against \$78\.84', note='Opus row rounds to $61 and $79 at whole-dollar precision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
