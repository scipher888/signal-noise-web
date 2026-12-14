import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-seven-models', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'Across seven frontier models'}


def check(ctx):
    return ctx.require('nethack', r'The seven AI models tested were', r'seven frontier models', note='The enumerated count is seven; the article does not classify all seven as frontier models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
