import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-tracebit-test', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Tracebit video game test', 'quote': 'a Tracebit test'}


def check(ctx):
    return ctx.require('nethack', r'The test was designed by cybersecurity threat deception company Tracebit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
