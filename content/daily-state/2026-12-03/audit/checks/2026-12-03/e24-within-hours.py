import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-within-hours', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Public review', 'quote': 'Within hours'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers deploy coding agents'), 'No timestamps establish an elapsed time in hours.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
