import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-generalization', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': "AISI's authors emphasize that this single case study does not settle how other monitors perform"}


def check(ctx):
    return ctx.require('uk2', r'Our experimental results come from one test using one monitor and one AI agent', r'can.t support strong implications for the results of other types of monitor evaluations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
