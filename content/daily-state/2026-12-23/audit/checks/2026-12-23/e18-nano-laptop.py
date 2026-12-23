import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-nano-laptop', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Mistral added that Nano runs research-grade math on a student laptop'}


def check(ctx):
    return ctx.require('mistral', r'Nano can even brings research-grade mathematical reasoning to a single laptop', r'Mistral 5 Nano, produced four solutions to Erdős problems on a student laptop')


if __name__ == '__main__':
    run_cli(CLAIM, check)
