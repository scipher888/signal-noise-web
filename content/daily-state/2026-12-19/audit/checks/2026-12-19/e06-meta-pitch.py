import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-meta-pitch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Meta releasing Muse Glimmer 1.5 as a thirty-billion-parameter Apache two point zero local coding model'}


def check(ctx):
    return ctx.require('meta', r'Introducing Muse Glimmer 1\.5, a 30-billion-parameter.*coding performance on a Mac or PC', r'Download the weights under Apache 2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
