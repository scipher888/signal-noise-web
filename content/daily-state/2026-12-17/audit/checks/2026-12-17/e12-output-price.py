import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-output-price', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': 'thirty dollars per million output tokens'}


def check(ctx):
    return ctx.require('gemini', r'Titanium is priced.*\$30 per million output tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
