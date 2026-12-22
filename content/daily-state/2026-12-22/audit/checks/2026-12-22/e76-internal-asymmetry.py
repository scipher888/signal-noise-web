import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-internal-asymmetry', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'the hinge is internal asymmetry'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Our own research models don.t have these limits'), 'Whether this asymmetry is the decisive issue is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
