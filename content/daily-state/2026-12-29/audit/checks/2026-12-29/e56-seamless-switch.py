import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-seamless-switch', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Developer boycott', 'quote': 'switched seamlessly'}


def check(ctx):
    return ctx.require('natolambert', r'Replacing my Claude usage fully.*has been seamless', note='Verifies Lambert described his own transition this way.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
