import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-backbone-share', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'over eighty percent of complexes'}


def check(ctx):
    return ctx.require('openai', r'In over 80% of the complexes, its backbone closely matched the deposited structure')


if __name__ == '__main__':
    run_cli(CLAIM, check)
