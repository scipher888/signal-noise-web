import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-constraints-against-mass-harm', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude constitution', 'quote': 'the published text still encodes strict constraints against mass harm'}


def check(ctx):
    return ctx.require('claude', r'Kill or disempower a large fraction of humanity or the human species as a whole', r'Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties', r'They are absolute', note='Current specification, not evidence of actual model compliance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
