import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-half-gain', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus commentary', 'quote': 'nearly half the gain came from the harness and tool router rather than raw model size'}


def check(ctx):
    q = ctx.find('pewdiepie2', r'\+13\.5 points from the Odysseus harness.*\+15\.0 from training')
    return ctx.need('pewdiepie2', q, '13.5 of 28.5 points is about 47%; the breakdown does not say whether the router was present or isolate its contribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
