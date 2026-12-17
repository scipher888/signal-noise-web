import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-frontier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'a frontier cybersecurity model'}


def check(ctx):
    return ctx.require('gemini', r'Gemini Titanium is our frontier cybersecurity model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
