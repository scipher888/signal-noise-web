import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-selune-version', 'artifact': 'takeaways', 'type': 'number', 'story': 'Selune', 'quote': 'Selune v0.2.0'}


def check(ctx):
    return ctx.require('selune', r'Selûne v0\.2\.0 — Morning Reverie')


if __name__ == '__main__':
    run_cli(CLAIM, check)
