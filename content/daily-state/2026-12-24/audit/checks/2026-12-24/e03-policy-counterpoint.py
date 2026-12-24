import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-policy-counterpoint', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'Sam Altman proposing a federal AI agency against an open-source congressional push'}


def check(ctx):
    return ctx.require('framing', r'Sam Altman Proposes Federal AI Agency Amid Congressional Open-Source Push', note='Amid supports juxtaposition, not a claim that the agency proposal was a response to the push.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
