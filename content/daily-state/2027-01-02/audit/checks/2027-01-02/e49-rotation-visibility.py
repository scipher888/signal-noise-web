import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-rotation-visibility', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': 'leaving users blind on which secrets to rotate'}


def check(ctx):
    return ctx.require('closed2', r'without telling affected users which turns/repos were uploaded means people have no idea which secrets or \.env files they actually need to rotate', note='Attributed concern, not proof that valid credentials were disclosed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
