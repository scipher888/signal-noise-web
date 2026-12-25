import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-index-limitations', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'uninspectable models, proprietary tests, and an unreconciled November line'}


def check(ctx):
    return ctx.require('openai2', r'models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'November figure estimated frontier growth.*the update does not reconcile it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
