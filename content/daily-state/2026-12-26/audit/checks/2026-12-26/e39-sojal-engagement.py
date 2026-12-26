import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-sojal-engagement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': 'On X, commentator Md Ismail Sojal drew over thirteen hundred likes'}


def check(ctx):
    return ctx.require('0x0sojalsec', r'(?:1,3\d{2}|13\d{2}|1\.[4-9]K)\s+likes\b', note='Verify engagement on Sojal’s post, not on the model card.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
