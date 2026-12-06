import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-treaty-impossibility', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI geopolitics', 'quote': 'treating AI as a zero-sum weapon to cripple China destroys any path to a future global treaty'}


def check(ctx):
    return ctx.need(None, None, 'Strategic counterfactual; its attribution and strength need separate verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
