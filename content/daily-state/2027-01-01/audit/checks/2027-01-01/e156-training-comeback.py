import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e156-training-comeback', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok five', 'quote': 'Jumping straight back toward the frontier on engineering tasks via SpaceX hardware loops and looped transformer depth is an undeniable training comeback.'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'coming back from the dead moment for xAI training'), 'Editorial judgment; the proposed causes are not isolated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
