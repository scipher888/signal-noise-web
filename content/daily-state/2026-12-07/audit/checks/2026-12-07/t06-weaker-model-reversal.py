import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-weaker-model-reversal', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Minimal agent harnesses', 'quote': 'while reversing on weaker models'}


def check(ctx):
    return ctx.require('freehand', r'With lower-tier models from the same families the order reverses and first-party harnesses win')


if __name__ == '__main__':
    run_cli(CLAIM, check)
