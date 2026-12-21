import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-goodwill', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeClaude backlash', 'quote': 'that grudging dependency leaves zero goodwill the moment a rival matches it'}


def check(ctx):
    return ctx.need(None, None, 'Speculative claim about future goodwill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
