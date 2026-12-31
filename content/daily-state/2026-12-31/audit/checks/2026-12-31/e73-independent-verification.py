import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-independent-verification', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'commentators stress independent verification is still needed'}


def check(ctx):
    return ctx.require('gadi_neelesh', r'The findings require independent verification', note='One supplied commentator explicitly says this; the scan separately notes the material has not been independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
