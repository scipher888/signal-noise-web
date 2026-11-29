import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-aisi-warning', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Monitor study', 'quote': 'warning that synthetic tests alone cannot prove monitors work in live deployments'}


def check(ctx):
    return ctx.require('uk2', r'monitor evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
