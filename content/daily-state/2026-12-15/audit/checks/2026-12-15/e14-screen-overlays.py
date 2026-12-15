import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-screen-overlays', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'while drawing text and visual overlays on screen'}


def check(ctx):
    return ctx.require('openai', r'Skydive can also communicate with you using text, drawings, and annotations that show on an overlay on top of your screen')


if __name__ == '__main__':
    run_cli(CLAIM, check)
