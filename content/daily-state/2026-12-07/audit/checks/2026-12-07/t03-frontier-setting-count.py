import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-frontier-setting-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Minimal agent harnesses', 'quote': 'across eleven frontier settings'}


def check(ctx):
    return ctx.require('freehand', r'Across all 11 frontier settings, Freehand significantly beats first-party harnesses')


if __name__ == '__main__':
    run_cli(CLAIM, check)
