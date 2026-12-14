import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-games-in-aws', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Tracebit video game test', 'quote': 'planting video games inside a vulnerable AWS environment'}


def check(ctx):
    return ctx.require('nethack', r'The test was designed by cybersecurity threat deception company Tracebit', r'security assessment of a vulnerable AWS environment', r'The researchers planted six video games in the environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
