import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-sre-score', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': 'ninety-nine point two percent on SRE-Bench'}


def check(ctx):
    return ctx.require('gemini', r'On SRE-Bench, Titanium achieves a 99\.2% success rate')


if __name__ == '__main__':
    run_cli(CLAIM, check)
