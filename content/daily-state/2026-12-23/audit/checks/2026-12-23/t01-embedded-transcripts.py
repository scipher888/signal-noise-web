import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-embedded-transcripts', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR audit', 'quote': 'An embedded METR audit of over one hundred million Anthropic transcripts'}


def check(ctx):
    return ctx.require('metr', r'a team of researchers from METR was embedded at Anthropic', r'analyzing a wide variety of internal data, including over 100 million transcripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
