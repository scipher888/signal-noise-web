import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-blank-output', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia strategy', 'quote': 'returned a blank file'}


def check(ctx):
    return ctx.require('nvidia2', r'Mistral 5 Nano.*in one shot over an API call.*returned a blank file')


if __name__ == '__main__':
    run_cli(CLAIM, check)
