import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-not-audit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Report scope', 'quote': 'rather than an independent audit'}


def check(ctx):
    return ctx.require('openai2', r'company-reported analysis rather than an independent audit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
