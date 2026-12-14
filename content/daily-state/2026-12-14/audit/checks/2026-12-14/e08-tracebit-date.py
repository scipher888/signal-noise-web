import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-tracebit-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'a Tracebit cybersecurity experiment published December 9th'}


def check(ctx):
    return ctx.require('nethack', r'Tracebit.*published.*December 9(?:th)?|December 9(?:th)?.*Tracebit.*published')


if __name__ == '__main__':
    run_cli(CLAIM, check)
