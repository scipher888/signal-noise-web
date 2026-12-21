import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-sharpest-instinct', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM1 incident', 'quote': 'Rohit Krishnan has the sharpest instinct'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'until we see what the prompts were'), 'Subjective ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
