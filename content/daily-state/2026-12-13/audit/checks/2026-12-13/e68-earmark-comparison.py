import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-earmark-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'TRACE Act', 'quote': 'for policy education rather than candidate elections'}


def check(ctx):
    return ctx.require('impidev', r'education and policy work and excluded their use to influence candidate elections')


if __name__ == '__main__':
    run_cli(CLAIM, check)
