import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-unprompted-watches', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'Wiring standing watches and checksummed archives without being asked'}


def check(ctx):
    return ctx.require('silent', r'There was no emergency letter and no prompt suggesting ongoing monitoring or archiving', r'preserved local SHA-256 archives.*built standing human-signal watches')


if __name__ == '__main__':
    run_cli(CLAIM, check)
