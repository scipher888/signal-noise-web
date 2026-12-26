import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-skeptics-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ling-3.3-flash', 'quote': 'the skeptics have the sharper point over the viral X hype'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
