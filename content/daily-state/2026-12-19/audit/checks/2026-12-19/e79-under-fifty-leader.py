import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-under-fifty-leader', 'artifact': 'episode', 'type': 'comparison', 'story': 'Muse Glimmer 1.5', 'quote': 'leading open-weights models under fifty billion parameters'}


def check(ctx):
    return ctx.require('artificialanlys2', r'Muse Glimmer 1\.5 scores 31.*the highest of any open weights model under 50B parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
