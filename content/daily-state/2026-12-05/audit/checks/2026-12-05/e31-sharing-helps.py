import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-sharing-helps', 'artifact': 'episode', 'type': 'opinion', 'story': 'Compute thresholds', 'quote': 'Sharing real efficiency data helps'}


def check(ctx):
    return ctx.need('sam_mccandlish', ctx.find('sam_mccandlish', r'We think this matters too much to keep to ourselves'), 'Editorial assessment of the benefit of disclosure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
