import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-internal-exemption', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'keeping internal research models unrestricted'}


def check(ctx):
    return ctx.require('anthropic', r'Our internal research models do not have these limits', note='Unrestricted with respect to the limits described, not an assertion that no internal safeguards exist.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
