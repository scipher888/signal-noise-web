import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-previous-gdpx', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude release', 'quote': "up from Opus five point five's eleven point nine percent"}


def check(ctx):
    return ctx.require('semianalysis_', r'Opus 5\.5 was SOTA at the start of November with 11\.9%', r'It scores 33\.7% on GDPx')


if __name__ == '__main__':
    run_cli(CLAIM, check)
