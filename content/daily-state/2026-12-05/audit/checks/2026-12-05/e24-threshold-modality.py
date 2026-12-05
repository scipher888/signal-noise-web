import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-threshold-modality', 'artifact': 'episode', 'type': 'number', 'story': 'Compute thresholds', 'quote': 'thresholds starting at ten to the twenty-sixth operations miss efficient frontier systems'}


def check(ctx):
    q = ctx.find('sam_mccandlish', r'rules that only start at 1e26 can miss really powerful models')
    return ctx.fail('sam_mccandlish', q, 'The figure matches, but the unqualified miss drops the source’s can.') if q else ctx.need('sam_mccandlish', None, 'Verify figure and modality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
