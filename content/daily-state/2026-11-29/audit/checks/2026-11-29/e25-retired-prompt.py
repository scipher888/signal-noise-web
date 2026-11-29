import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-retired-prompt', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': 'built on GPT-5.4 with its former monitoring prompt'}


def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4 with a retired monitoring prompt previously used by OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
