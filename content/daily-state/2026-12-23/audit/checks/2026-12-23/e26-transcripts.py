import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-transcripts', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'over one hundred million transcripts'}


def check(ctx):
    return ctx.require('metr', r'analyzing a wide variety of internal data, including over 100 million transcripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
