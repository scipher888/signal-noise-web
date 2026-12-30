import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-consciousness-interview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'an October Ground Level AI interview showed Navon clashing with Anthropic insiders over machine consciousness'}


def check(ctx):
    return ctx.require('claude2', r'Oct 09, 2026', r'Rabbi Mois Navon didn.t believe Claude was conscious', r'One Anthropic participant.s response, he recalls', r'In a phone interview with Ground Level AI, he expanded on his disagreements', note='The interview reports Navon’s recollection of the clash.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
