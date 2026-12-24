import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-five-principles', 'artifact': 'episode', 'type': 'number', 'story': 'Federal AI agency', 'quote': 'urged five principles'}


def check(ctx):
    return ctx.require('sama', r'Here are our principles', r'focus exclusively on the handful', r'set common capability limits', r'place limits on how smart AI can be relative to people', r'a national framework is better than a state-by-state approach', r'lead the development of international standards', note='The five distinct proposals are listed under the principles heading.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
