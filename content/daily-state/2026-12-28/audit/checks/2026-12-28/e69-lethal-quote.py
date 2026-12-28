import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-lethal-quote', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'he wrote that Claude should be allowed to kill in some circumstances'}


def check(ctx):
    return ctx.require('anthropic2', r'I believe Claude should be allowed to kill in some circumstances,. Anthropic engineer Michael Graczyk replied')


if __name__ == '__main__':
    run_cli(CLAIM, check)
