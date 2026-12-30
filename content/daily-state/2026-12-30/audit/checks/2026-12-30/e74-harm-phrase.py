import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-harm-phrase', 'artifact': 'episode', 'type': 'quote', 'story': 'Claude constitution', 'quote': 'severe or irreversible harm in the world'}


def check(ctx):
    return ctx.require('wallyrashid', r'In January 2026, the constitution said Claude should not take actions that could cause .severe or irreversible harm in the world', note='Quoted by Rashid; the January text is not supplied as a separate snapshot.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
