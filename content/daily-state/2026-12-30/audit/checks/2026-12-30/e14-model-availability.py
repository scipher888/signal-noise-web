import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-model-availability', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': 'widely available models'}


def check(ctx):
    return ctx.require('deepmind', r'widely available AI models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
