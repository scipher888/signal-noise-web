import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-nano-price', 'artifact': 'episode', 'type': 'number', 'story': 'NemoChonks', 'quote': 'Nano priced at ten and a half cents per million input tokens'}


def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Nano at: \$0\.105 input / M')


if __name__ == '__main__':
    run_cli(CLAIM, check)
