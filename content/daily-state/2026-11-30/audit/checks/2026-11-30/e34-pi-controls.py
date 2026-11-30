import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-pi-controls', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega benchmarks', 'quote': 'A tuned pi baseline with pinned instructions and a reply guard'}


def check(ctx):
    return ctx.require('bottega', r'against pi with a reply guard and pinned instructions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
