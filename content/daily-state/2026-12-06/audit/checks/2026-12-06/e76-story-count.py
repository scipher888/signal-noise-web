import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-story-count', 'artifact': 'episode', 'type': 'number', 'story': 'Takeaway', 'quote': 'both stories'}


def check(ctx):
    return ctx.require('framing', r'STORY: Paying for compute emerges as bottleneck for self-sustaining autonomous agents', r'STORY: Debate over US-China ASI race, compute leads, and export-control durability', note='The scan identifies the two stories referred to by the takeaway.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
