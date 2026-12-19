import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-critics-stronger', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic pretraining restrictions', 'quote': 'critics like Miles Brundage and Nathan Lambert have the stronger case'}


def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'I would be more sympathetic'), 'Strength of the case is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
