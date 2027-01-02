import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-hallucination-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Grok terms', 'quote': 'a six point one five percent hallucination rate'}


def check(ctx):
    return ctx.require('tokengremlin', r'hallucination rate on Artificial Analysis, 6\.15% against 31% for Opus 5\.6', note='This is the commentator’s cited figure, not direct benchmark verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
