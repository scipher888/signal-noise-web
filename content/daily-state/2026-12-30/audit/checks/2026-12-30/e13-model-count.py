import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-model-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind intrusion', 'quote': 'two widely available models'}


def check(ctx):
    return ctx.require('deepmind', r'copies of code from versions of two widely available AI models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
