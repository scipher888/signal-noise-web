import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-public-race', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math manuscripts', 'quote': 'The timing sharpens a public race with Anthropic'}


def check(ctx):
    return ctx.need(None, None, 'Interpretation of competition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
