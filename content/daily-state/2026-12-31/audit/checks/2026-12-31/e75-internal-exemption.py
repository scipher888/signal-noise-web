import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-internal-exemption', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'while internal models stay exempt'}


def check(ctx):
    return ctx.require('layton_gott', r'intentionally limiting those capabilities in their publicly released models while exempting their own internal research models', note='Attributed to Gott and scoped to research capabilities, not all rules.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
