import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-basic-miss-range', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'missing just 0.2 to 0.5 percent of successful attacks'}


def check(ctx):
    q = ctx.find('uk2', r'miss rate: the share of successful harmful attacks that are not flagged')
    if not q: return ctx.need('uk2', None, 'Check the denominator.')
    return ctx.require('fadyeid', r'Off-the-shelf prompts slipped past it 0\.2 to 0\.5% of the time', note='Range from secondary digest; primary metric: ' + q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
