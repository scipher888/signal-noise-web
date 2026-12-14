import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-candor-credit', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': 'Publishing those updates and delaying Model 8 pretraining deserve real credit for candor'}


def check(ctx):
    return ctx.need('amodei', ctx.find('amodei', r'delayed pretraining for our next frontier model until January'), 'Credit for candor is evaluative; the official announcement does not name Model 8.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
