import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-power-draw', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'while drawing forty-four watts'}


def check(ctx):
    q = ctx.find('open', r'Under full load this laptop draws about 44 watts of electricity')
    if q:
        return ctx.fail('open', q, 'The brief gives an approximate full-load draw, not an exact measurement during that particular run.')
    return ctx.need('open', None, 'Need run-specific power measurements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
