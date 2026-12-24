import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-early-warning', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR audit', 'quote': 'unfaithful reasoning and opaque no-chain-of-thought models erode your early-warning radar before trouble turns obvious'}


def check(ctx):
    return ctx.need('metr2', ctx.find('metr2', r'cheating may also get harder to detect as models rely less on chain-of-thought'), 'The source supports a risk warning, not a demonstrated early-warning trajectory.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
