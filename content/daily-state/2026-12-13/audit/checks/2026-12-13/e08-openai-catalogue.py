import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-openai-catalogue', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'OpenAI uploaded seven hundred forty-eight manuscripts grouped into three hundred seventy-nine families to its public GitHub repository'}


def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'mathPublic', r'The current catalogue contains 748 manuscripts organized into 379 families')


if __name__ == '__main__':
    run_cli(CLAIM, check)
