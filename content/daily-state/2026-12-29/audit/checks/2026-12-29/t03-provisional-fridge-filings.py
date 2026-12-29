import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-provisional-fridge-filings', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Foldseek patent filings', 'quote': 'provisional FRIDGE enzyme patent filings'}


def check(ctx):
    return ctx.require('steinegger', r'FRIDGE, a newly described family of DNA-cutting enzymes', r'Its filings related to FRIDGE are provisional applications, which secure an early date but aren.t granted patents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
