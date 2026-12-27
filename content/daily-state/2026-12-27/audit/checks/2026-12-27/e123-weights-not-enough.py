import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-weights-not-enough', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI industry outlook', 'quote': 'these four debates show that raw model weights no longer decide the race on their own'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'A raw model answering a single prompt'), 'Industry-wide conclusion requires editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
