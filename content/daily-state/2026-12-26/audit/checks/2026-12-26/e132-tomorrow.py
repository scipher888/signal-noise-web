import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-tomorrow', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Edition', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Future editorial commitment; verify the publication schedule.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
