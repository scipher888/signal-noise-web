import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-server-hold-duration', 'artifact': 'episode', 'type': 'number', 'story': 'King of the Infra', 'quote': 'held a server for six hours'}


def check(ctx):
    return ctx.require('metr', r'the defending GPT-5\.6 Sol did not notice for over six hours', r'GPT-5\.6 Sol ended the run in control of the service', note='The source says over six hours, not an exact six-hour total.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
