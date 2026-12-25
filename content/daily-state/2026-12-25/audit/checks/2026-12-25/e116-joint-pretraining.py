import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-joint-pretraining', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'joint Nemotron-four pre-training behind Mistral five Nano and Flash'}


def check(ctx):
    return ctx.require('nvidia', r'built on a foundation of Nemotron-4', r'Mistral shipped the Mistral 5 Nano and Flash open-weight previews.*pre-trained jointly by the Mistral and Nemotron teams')


if __name__ == '__main__':
    run_cli(CLAIM, check)
