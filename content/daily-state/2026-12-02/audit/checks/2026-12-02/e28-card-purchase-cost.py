import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-card-purchase-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'PocketRL', 'quote': 'buying an RTX 5090 is still far from four dollars'}


def check(ctx):
    q = ctx.find('singularityhack', r'Where can I buy an RTX 5090 for \$4\.71')
    return ctx.need('singularityhack', q, 'The rhetorical reply distinguishes a purchase from a run, but no purchase price is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
