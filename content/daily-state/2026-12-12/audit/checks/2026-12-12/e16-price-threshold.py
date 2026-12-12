import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-price-threshold', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra launch', 'quote': 'below two hundred seventy-two thousand input tokens'}


def check(ctx):
    return ctx.require('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40')


if __name__ == '__main__':
    run_cli(CLAIM, check)
