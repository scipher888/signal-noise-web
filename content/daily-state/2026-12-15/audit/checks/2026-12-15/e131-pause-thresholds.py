import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-pause-thresholds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Human Understanding', 'quote': 'Without concrete pause thresholds defined in advance'}


def check(ctx):
    return ctx.require('openai22', r'These measurements should inform when further development must slow or pause, though how to translate them into concrete limits remains an open question')


if __name__ == '__main__':
    run_cli(CLAIM, check)
