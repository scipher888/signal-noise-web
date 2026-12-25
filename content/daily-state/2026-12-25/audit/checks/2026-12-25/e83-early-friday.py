import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-early-friday', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'early Friday'}


def check(ctx):
    return ctx.require('openai2', r'Dec 25, 2026, 05:27 UTC', note='December 25, 2026 was Friday; early refers to UTC.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
