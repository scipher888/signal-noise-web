import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-transcript-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR audit', 'quote': 'over one hundred million Anthropic transcripts'}


def check(ctx):
    return ctx.require('metr', r'Over 100 million\d* transcripts from production RL runs for eight near-frontier models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
