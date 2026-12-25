import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-annual-gain', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'roughly twenty-two points in twenty twenty-six'}


def check(ctx):
    return ctx.require('openai2', r'its highest score rose about 22 points in 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
