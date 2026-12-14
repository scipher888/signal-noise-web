import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-tarpit-history', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': 'classic network tarpits slowed down early internet worms'}


def check(ctx):
    return ctx.require('nethack', r'network tarpits.*(?:slowed|delayed).*worms')


if __name__ == '__main__':
    run_cli(CLAIM, check)
