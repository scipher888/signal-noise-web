import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-hinton-is-right', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed', 'quote': 'Hinton is right that model weights are not ordinary software'}


def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'He has no problem with open-source software'), 'Agreement with Hinton is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
