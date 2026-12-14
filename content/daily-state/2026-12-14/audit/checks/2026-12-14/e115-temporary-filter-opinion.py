import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-temporary-filter-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tracebit game traps', 'quote': 'once frontier models like GPT-6 Astra recognize the detour and hack around it, games stop being a real defense and become a temporary filter against sloppy agents'}


def check(ctx):
    return ctx.need('nethack', ctx.find('nethack', r'GPT-6 Astra was the least susceptible to distraction'), 'The model comparison does not settle the broader forecast.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
