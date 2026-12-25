import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-tracking-hires', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'intelligence-community tracking hires'}


def check(ctx):
    return ctx.require('nvidia', r'has hired veterans of the intelligence community as employees.*end-use concerns', r'Nvidia is building an intelligence team for chip tracking')


if __name__ == '__main__':
    run_cli(CLAIM, check)
