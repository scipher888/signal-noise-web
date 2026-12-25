import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-internal-index', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'internal capability index'}


def check(ctx):
    return ctx.require('openai', r'OpenAI tracks an internal version of Epoch AI.s capabilities index')


if __name__ == '__main__':
    run_cli(CLAIM, check)
