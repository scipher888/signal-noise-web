import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-dustin-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': "commentator Dustin criticized Anthropic's biology grant program for filing patent applications on eight of two hundred seventy Claude-generated conjectures before university labs ran tests"}


def check(ctx):
    return ctx.require('r0ck3t23', r'Anthropic ran Claude over public biology data, generated 270 conjectures.*grants for outside scientists to test them', r'Before a single university lab touched a bench, Anthropic had already filed patent applications covering 8 of those conjectures', note='Verifies the commentator’s allegation only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
