import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-arrogance-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Developer boycott', 'quote': 'Opus five point six acts arrogant'}


def check(ctx):
    return ctx.need('gegam245074', ctx.find('gegam245074', r'Opus 5\.6 is the most arrogant model I.ve ever come across'), 'Arrogant is a subjective judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
