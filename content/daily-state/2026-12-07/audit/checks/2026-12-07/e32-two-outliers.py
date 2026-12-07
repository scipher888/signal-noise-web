import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-two-outliers', 'artifact': 'episode', 'type': 'comparison', 'story': 'Writer study', 'quote': 'Two Anthropic models stood far apart from the other thirteen'}


def check(ctx):
    return ctx.require('claude', r'Claude Opus 5\.5 .*Claude Fable 5\.2 .*sit well above all 13 other models', r'Anthropic Claude Opus 5\.5 and Fable 5\.2')


if __name__ == '__main__':
    run_cli(CLAIM, check)
