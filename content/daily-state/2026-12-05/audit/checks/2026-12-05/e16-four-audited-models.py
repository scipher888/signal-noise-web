import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-four-audited-models', 'artifact': 'episode', 'type': 'number', 'story': 'Loss as a safety gate', 'quote': "Anthropic's internal audits across four recent Claude models"}


def check(ctx):
    return ctx.require('anthropic', r'Claude Haiku 5\.5, Sonnet 5\.5, Opus 5\.5, and Fable 5\.2 went through post-training around the same time', r'Their overall misalignment scores in our automated audits improve in that order')


if __name__ == '__main__':
    run_cli(CLAIM, check)
