import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-dealroom-objections', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'Dealroom notes relies on uninspectable systems and proprietary tests alongside an unreconciled prior figure'}


def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'the update does not reconcile it with the new numbers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
