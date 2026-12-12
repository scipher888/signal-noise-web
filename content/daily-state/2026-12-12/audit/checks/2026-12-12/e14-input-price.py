import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-input-price', 'artifact': 'episode', 'type': 'number', 'story': 'Astra launch', 'quote': 'eight dollars per million input tokens'}


def check(ctx):
    return ctx.require('gpt', r'prices per million tokens are unchanged from GPT-6\.2 Astra \(\$8 for input,')


if __name__ == '__main__':
    run_cli(CLAIM, check)
