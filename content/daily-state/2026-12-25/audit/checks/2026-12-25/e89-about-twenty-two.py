import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-about-twenty-two', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'roughly twenty-two points'}


def check(ctx):
    return ctx.require('openai2', r'highest score rose about 22 points')


if __name__ == '__main__':
    run_cli(CLAIM, check)
