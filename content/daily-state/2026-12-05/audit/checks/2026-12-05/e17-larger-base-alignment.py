import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-larger-base-alignment', 'artifact': 'episode', 'type': 'comparison', 'story': 'Loss as a safety gate', 'quote': 'larger pretrained bases scored better on alignment than smaller ones'}


def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'overall misalignment scores in our automated audits improve in that order')


if __name__ == '__main__':
    run_cli(CLAIM, check)
