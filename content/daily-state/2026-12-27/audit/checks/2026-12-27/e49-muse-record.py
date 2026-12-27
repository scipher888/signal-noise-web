import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-muse-record', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': "led by Meta's Muse Glimmer one point five"}


def check(ctx):
    return ctx.require('open', r'Meta.s Muse Glimmer 1\.5.*sets an under-40-billion-parameter record', note='Supports the overall ECI record, not a lead on every benchmark.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
