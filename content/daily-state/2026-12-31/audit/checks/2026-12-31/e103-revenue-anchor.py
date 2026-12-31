import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-revenue-anchor', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok distillation', 'quote': 'that supplier anchors your compute revenue'}


def check(ctx):
    return ctx.need('ric_rtp', ctx.find('ric_rtp', r'Customer B.*34\.5% of its revenue'), 'Reported share is of total revenue; whether it anchors compute revenue requires judgment and segment data.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
