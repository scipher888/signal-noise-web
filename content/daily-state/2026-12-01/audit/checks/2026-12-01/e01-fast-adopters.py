import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-fast-adopters', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI Productivity', 'quote': 'companies that moved fast on AI'}


def check(ctx):
    return ctx.require('mollick', r'I keep hearing the same story when I speak to executives at companies that have aggressively adopted AI', note='Mollick is describing what he hears from executives at aggressive adopters.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
