import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-small-org-capacity', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ramp audit', 'quote': 'smaller organizations often lack'}


def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'may not work for everyone'), 'The source does not identify organization size or quantify how often capability is lacking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
