import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-looped-model-size', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'Grok four point eight became a one point eight trillion parameter looped model'}


def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model', note='Musk’s announced selection, not a verified release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
