import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-policy-priority', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI governance', 'quote': 'The real work ahead is not building registration walls around public repositories, but building verification and attribution standards strong enough for a world where anyone can run frontier reasoning on a desk'}


def check(ctx):
    return ctx.need(None, None, 'Normative policy recommendation with a forecast.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
