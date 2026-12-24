import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-diffusion-prediction', 'artifact': 'episode', 'type': 'opinion', 'story': 'Federal AI agency', 'quote': 'Model capabilities will diffuse regardless of licensing boards'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'Stopping the diffusion of technology is a terribly tricky thing to do'), 'This is a prediction, not a verified outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
