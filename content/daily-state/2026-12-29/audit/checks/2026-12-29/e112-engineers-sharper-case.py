import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-engineers-sharper-case', 'artifact': 'episode', 'type': 'opinion', 'story': 'Developer boycott', 'quote': 'the defecting engineers have the sharper case, even accounting for X hyperbole'}


def check(ctx):
    return ctx.need('swyx', ctx.find('swyx', r'i think some of this is overreacting'), 'Relative merits are editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
