import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-opus-maker', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': "Anthropic's Claude Opus 4.6"}


def check(ctx):
    return ctx.require('framing', r'Anthropic.s Claude Opus 4\.6\b', note='The scan does not identify this model as a participant in the test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
