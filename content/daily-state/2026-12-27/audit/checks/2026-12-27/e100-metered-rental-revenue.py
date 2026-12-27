import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-metered-rental-revenue', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia strategy', 'quote': 'Renting chips where compliance scrutiny is tight also smartly turns cyclical hardware booms into metered utility revenue'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Wherever there are export-control or end-use questions.*rent it instead'), 'The plan is sourced; whether it is smart or will behave like utility revenue is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
