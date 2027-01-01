import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-skeptics-gating', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': 'Skeptics noted gated beta access'}


def check(ctx):
    return ctx.require('spacexsi2', r'Gated availability & hype:.*public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex')


if __name__ == '__main__':
    run_cli(CLAIM, check)
