import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-no-meta-api', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Muse Glimmer 1.5', 'quote': 'Meta offers no hosted API at launch'}


def check(ctx):
    return ctx.require('artificialanlys2', r'Meta is not serving the model on its API at launch')


if __name__ == '__main__':
    run_cli(CLAIM, check)
