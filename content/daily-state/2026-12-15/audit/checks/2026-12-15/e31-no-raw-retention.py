import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-no-raw-retention', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'raw screen video and audio are never stored'}


def check(ctx):
    return ctx.require('openai', r'The images, videos, and audio from the Skydive app are never stored or retained')


if __name__ == '__main__':
    run_cli(CLAIM, check)
