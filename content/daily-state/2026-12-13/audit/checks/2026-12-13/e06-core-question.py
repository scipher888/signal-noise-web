import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-core-question', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI governance', 'quote': 'the core question is whether our rules for verifying, crediting, and gating AI still work'}


def check(ctx):
    return ctx.need(None, None, 'Editorial framing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
