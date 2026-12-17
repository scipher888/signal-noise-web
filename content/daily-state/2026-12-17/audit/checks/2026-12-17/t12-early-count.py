import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-early-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini Titanium launch', 'quote': 'over one hundred early zero-days in forty-eight hours'}


def check(ctx):
    return ctx.require('gemini', r'early testing program, we shared Titanium for 48 hours', r'discovering and reporting more than 100 zero-days')


if __name__ == '__main__':
    run_cli(CLAIM, check)
