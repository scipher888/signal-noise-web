import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-music', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'One user noticed it misheard a prompt and offered to play music'}


def check(ctx):
    return ctx.require('alibaba_qwen', r'@TheAlFind.*misheard it once and already offered to put on music')


if __name__ == '__main__':
    run_cli(CLAIM, check)
