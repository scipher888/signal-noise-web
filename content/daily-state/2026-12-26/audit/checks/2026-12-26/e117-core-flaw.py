import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-core-flaw', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR control report', 'quote': "Kai's slippery-slope warning hits the core flaw"}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'makes us more susceptible to normalizing their failures'), 'The warning is attributable; its importance is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
