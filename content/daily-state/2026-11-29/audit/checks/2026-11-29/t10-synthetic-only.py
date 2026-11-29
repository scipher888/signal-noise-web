import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-synthetic-only', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Monitor study', 'quote': 'synthetic tests alone cannot prove monitors work in live deployments'}


def check(ctx):
    return ctx.require('uk2', r'evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
