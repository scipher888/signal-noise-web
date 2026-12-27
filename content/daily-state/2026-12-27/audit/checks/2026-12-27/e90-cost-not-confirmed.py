import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-cost-not-confirmed', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'arithmetic confirms two hundred forty-four million dollars in compute cost'}


def check(ctx):
    q = ctx.find('spacex', r'At \$2\.31 per GPU hour.*about \$244 million')
    if q and ctx.find('spacex', r'We can check the arithmetic, not the premises'):
        return ctx.fail('spacex', q, 'About $244 million follows from assumed inputs; the actual compute cost was not confirmed.')
    return ctx.need('spacex', q, 'Check whether the figure is an estimate or an actual cost.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
