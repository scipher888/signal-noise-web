import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-configurable', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'cyber-misuse controls are configurable for authorized partners'}


def check(ctx):
    return ctx.require('gemini', r'cyber-misuse controls are configurable for authorized security testing in Fairwind Beacon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
