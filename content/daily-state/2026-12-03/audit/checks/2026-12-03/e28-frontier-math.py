import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-frontier-math', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal statement', 'quote': 'Agencies reported that frontier Super Intelligence models solved complex previously unsolved math problems'}


def check(ctx):
    return ctx.require('pqc', r'latest generation of SI models.*frontier.*demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics')


if __name__ == '__main__':
    run_cli(CLAIM, check)
