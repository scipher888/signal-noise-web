import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-github-count', 'artifact': 'episode', 'type': 'number', 'story': 'AI math manuscripts', 'quote': 'Seven hundred forty-eight math manuscripts landed on GitHub'}


def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'The current catalogue contains 748 manuscripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
