import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e155-real-world-validation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'whether gated benchmark wins hold up once ordinary developers test the model in the wild'}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'cannot yet freely access Grok 5 beyond the request-gated beta'), 'Access is gated; later production outcomes remain unknown.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
