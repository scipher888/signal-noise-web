import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-tripled-limits', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': "GPT-6.3 Astra's tripled usage limits"}


def check(ctx):
    return ctx.require('gpt63', r'increasing GPT-6\.3 Astra usage by 3x compared to GPT-6\.2 Astra for ChatGPT Plus, Pro, and Business users')


if __name__ == '__main__':
    run_cli(CLAIM, check)
