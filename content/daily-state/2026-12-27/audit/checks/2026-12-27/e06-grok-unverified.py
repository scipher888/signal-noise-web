import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-grok-unverified', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': "SpaceX's unverified claims for a looped Grok four point eight"}


def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model', r'the model is not public, the chart is Musk.s own')


if __name__ == '__main__':
    run_cli(CLAIM, check)
