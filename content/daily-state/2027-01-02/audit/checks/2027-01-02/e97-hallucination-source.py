import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-hallucination-source', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok terms', 'quote': 'a six point one five percent hallucination rate cited from Artificial Analysis'}


def check(ctx):
    return ctx.require('tokengremlin', r'hallucination rate on Artificial Analysis, 6\.15%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
