import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-four-by-four', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'four-attempt average across four math benchmarks'}


def check(ctx):
    return ctx.require('riemann', r'on each of four public benchmarks', r'We sample four proofs per problem', r'Pass@4 is the fraction of problems with at least one accepted proof', r'The average gives each benchmark equal weight')


if __name__ == '__main__':
    run_cli(CLAIM, check)
