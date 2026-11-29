import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-separate-monitor', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': 'without ever tuning an attack against GPT-5.4 directly'}


def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4 with a retired monitoring prompt', r'only developed our attacks using feedback from a separate monitor model to the one being evaluated')


if __name__ == '__main__':
    run_cli(CLAIM, check)
