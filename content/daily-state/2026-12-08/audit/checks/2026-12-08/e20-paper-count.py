import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-paper-count', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'After six months, treated researchers had not submitted or posted more papers than controls'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'after six months.*treated participants submitted or posted exactly as many papers as controls', r'didn.t submit or post significantly more papers', 'The detailed result is no significant increase, not a literal no-increase claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
