import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-erdil-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI timelines', 'quote': "Google DeepMind's Ege Erdil"}


def check(ctx):
    return ctx.require('framing', r'Google DeepMind.s Ege Erdil|Ege Erdil.*Google DeepMind', note='The framing does not identify Erdil’s affiliation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
