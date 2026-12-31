import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-permanent-cutoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok distillation', 'quote': 'Grok trainers stay permanently cut off'}


def check(ctx):
    return ctx.require('spacex', r'The SpaceX engineers who worked on training Grok are permanently cut off')


if __name__ == '__main__':
    run_cli(CLAIM, check)
