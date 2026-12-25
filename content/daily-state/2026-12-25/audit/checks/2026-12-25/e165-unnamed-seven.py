import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e165-unnamed-seven', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'seven unnamed models'}


def check(ctx):
    return ctx.require('openai2', r'The seven added models were not named or described')


if __name__ == '__main__':
    run_cli(CLAIM, check)
