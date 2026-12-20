import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-maintainers-classification', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'MITNC license', 'quote': 'maintainers note the license is source-available rather than OSI-approved open source'}


def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source or FSF Free Software')


if __name__ == '__main__':
    run_cli(CLAIM, check)
