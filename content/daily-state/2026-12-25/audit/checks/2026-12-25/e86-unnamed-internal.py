import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-unnamed-internal', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'unnamed internal models'}


def check(ctx):
    return ctx.require('openai2', r'previously unpublished internal models', r'The seven added models were not named or described')


if __name__ == '__main__':
    run_cli(CLAIM, check)
