import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-gruber-trust', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'John Gruber noted eroding developer trust'}


def check(ctx):
    return ctx.require('anthropic222', r'By John Gruber', r'Trust in Claude Is Eroding', r'that would .undermine my trust. too', note='Commentary citing a researcher’s account, not a broad survey.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
