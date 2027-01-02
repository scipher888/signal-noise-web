import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-local-storage', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': 'unzeroed local databases and microphone clips remain on disk'}


def check(ctx):
    return ctx.require('closed2', r'Same client still leaves deleted threads intact.*unzeroed SQLite freelists.*keeps unencrypted local mic audio')


if __name__ == '__main__':
    run_cli(CLAIM, check)
