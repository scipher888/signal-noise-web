import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-dealroom-caveats', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'Dealroom notes the jump relies on uninspectable models, proprietary tests, and an unreconciled November line citing sixteen point four points of annual growth'}


def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
