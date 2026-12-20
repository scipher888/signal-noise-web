import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-license-campaign', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'developers launching an anti-Anthropic software license and cancellation campaign'}


def check(ctx):
    return ctx.require('framing', r'Developers launch MIT \+ NO CLAUDE license .* and Dump Claude campaign against Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
