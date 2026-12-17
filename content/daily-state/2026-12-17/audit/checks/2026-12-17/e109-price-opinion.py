import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-price-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Requesty benchmark', 'quote': 'ignore the horse-race headline and respect the price curve'}


def check(ctx):
    return ctx.need(None, None, 'Editorial recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
