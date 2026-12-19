import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-meta-model-size', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'thirty-billion-parameter dense multimodal model'}


def check(ctx):
    return ctx.require('meta', r'Muse Glimmer 1\.5, a 30-billion-parameter dense multimodal language model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
