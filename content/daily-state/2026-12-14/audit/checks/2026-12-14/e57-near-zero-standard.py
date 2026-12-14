import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-near-zero-standard', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'Anthropic evaluates each deployment step against a near-zero catastrophe standard'}


def check(ctx):
    return ctx.require('amodei', r'each.*deployment.*near.zero.*catastroph|near.zero.*catastroph.*each.*deployment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
