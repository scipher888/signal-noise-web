import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-charters-over-scripts', 'artifact': 'episode', 'type': 'opinion', 'story': 'Shared Skills', 'quote': 'pointing toward team charters rather than step-by-step scripts'}


def check(ctx):
    q = ctx.find('mollick', r'Alongside the remaining tactical skills, that could eventually include something like a charter')
    return ctx.need('mollick', q, 'This is a forecast; Mollick suggests a charter alongside remaining tactical skills, not wholesale replacement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
