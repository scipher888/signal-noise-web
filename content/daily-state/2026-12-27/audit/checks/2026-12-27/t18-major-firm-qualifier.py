import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-major-firm-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'RefineICL-2 licensing', 'quote': 'major firm'}


def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch')


if __name__ == '__main__':
    run_cli(CLAIM, check)
