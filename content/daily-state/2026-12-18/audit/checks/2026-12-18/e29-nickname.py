import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-nickname', 'artifact': 'episode', 'type': 'qualifier', 'story': 'NemoChonks', 'quote': 'nicknamed the NemoChonks'}


def check(ctx):
    return ctx.require('mistralai', r'Mistral 5 Nano and Flash, aka the NemoChonks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
