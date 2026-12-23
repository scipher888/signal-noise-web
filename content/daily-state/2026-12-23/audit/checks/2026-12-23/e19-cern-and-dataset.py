import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-cern-and-dataset', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Discovery will train a CERN particle-collision model and co-build an open math dataset'}


def check(ctx):
    return ctx.support_or_contradict('mistral', r'Discovery will train a CERN particle-collision model', r'With CERN, Mistral signed a statement of intent to build a specialized physical model trained on billions of simulated LHC collisions', 'The CERN component is a statement of intent, not a confirmed training commitment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
