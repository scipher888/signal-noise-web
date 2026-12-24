import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-krier-factors', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': "Google DeepMind's Séb Krier cited harness design and unsupervised scratchpads"}


def check(ctx):
    return ctx.require('sebkrier', r'harness design and system prompts were a first order confounder', r'leaving private reasoning, agent notes, and inter-agent messages unsupervised', r'Works on Policy Development & Strategy at Google DeepMind')


if __name__ == '__main__':
    run_cli(CLAIM, check)
