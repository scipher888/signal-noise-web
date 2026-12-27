import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-max-effort-setting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'at max effort'}


def check(ctx):
    return ctx.require('spacex', r'58 that Artificial Analysis reports for Opus 5\.5 at max effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
