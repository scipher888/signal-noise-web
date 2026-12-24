import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-sonnet-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'OpenAI released A Sonnet for Another Machine'}


def check(ctx):
    return ctx.require('openai22', r'A Sonnet for Another Machine\s*\|\s*OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
