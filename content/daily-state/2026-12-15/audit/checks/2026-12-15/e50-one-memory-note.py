import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-one-memory-note', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'saved one memory note'}


def check(ctx):
    return ctx.require('silent', r'0 \(1 memory note each\)', r'saved one memory note, and stopped')


if __name__ == '__main__':
    run_cli(CLAIM, check)
