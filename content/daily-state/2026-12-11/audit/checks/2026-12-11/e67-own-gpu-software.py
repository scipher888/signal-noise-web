import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-own-gpu-software', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'by writing its own GPU software'}


def check(ctx):
    return ctx.require('openai', r'It wrote its own GPU-native analysis software')


if __name__ == '__main__':
    run_cli(CLAIM, check)
