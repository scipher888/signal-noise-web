import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-delay-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': "Anthropic's risk update notes he recently announced a delay in pretraining the next frontier model until January"}


def check(ctx):
    return ctx.require('amodei', r'As our CEO, Dario Amodei, wrote in a recent essay, we.ve delayed pretraining for our next frontier model until January')


if __name__ == '__main__':
    run_cli(CLAIM, check)
