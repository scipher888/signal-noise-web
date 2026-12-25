import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-forecast-overshoot', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'a twenty-point-seven-point drug forecast overshoot'}


def check(ctx):
    return ctx.require('gemini4', r'overshooting suppression by 20\.7 percentage points')


if __name__ == '__main__':
    run_cli(CLAIM, check)
