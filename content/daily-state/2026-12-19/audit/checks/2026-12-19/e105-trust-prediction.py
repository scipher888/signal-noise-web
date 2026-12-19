import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-trust-prediction', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Live-1.2', 'quote': 'trust will hinge on catching errors early'}


def check(ctx):
    return ctx.need(None, None, 'Prediction about user trust.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
