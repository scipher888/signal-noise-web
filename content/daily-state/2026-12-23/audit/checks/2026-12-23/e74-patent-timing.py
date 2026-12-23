import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-patent-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'before university labs ran tests'}


def check(ctx):
    return ctx.require('r0ck3t23', r'Before a single university lab touched a bench, Anthropic had already filed patent applications', note='Verifies the attributed timing allegation only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
