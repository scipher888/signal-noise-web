import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-system-and-test-access', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'relies on uninspectable systems and proprietary tests'}


def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
