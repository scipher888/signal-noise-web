import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-credence', 'artifact': 'episode', 'type': 'opinion', 'story': 'Safety departures', 'quote': 'the departing researchers deserve more credence than corporate talking points, regardless of who amplifies them online'}


def check(ctx):
    return ctx.need(None, None, 'Comparative credibility is a human judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
