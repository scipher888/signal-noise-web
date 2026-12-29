import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-commercial-use', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': "Foldseek's license permits commercial use"}


def check(ctx):
    return ctx.require('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')


if __name__ == '__main__':
    run_cli(CLAIM, check)
