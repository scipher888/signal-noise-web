import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-nano-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Cohere Transcribe', 'quote': 'a four hundred fifty million parameter Nano variant'}


def check(ctx):
    return ctx.require('cohere', r'Transcribe 2 Nano: a 450M-parameter option')


if __name__ == '__main__':
    run_cli(CLAIM, check)
