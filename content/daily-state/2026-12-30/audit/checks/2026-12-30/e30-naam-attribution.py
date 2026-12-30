import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-naam-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Technologist Ramez Naam countered that any stolen weights lose value daily as open-weight models improve'}


def check(ctx):
    return ctx.require('ramez', r'Author and technologist \(Ramez Naam\)', r'The Google model weights that were stolen \(presuming that.s what was taken\) decline in value every day, as open weight models improve', note='The conditional is about the weights in this incident, not a universal rule.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
