import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-vendor-lens', 'artifact': 'episode', 'type': 'opinion', 'story': 'Writer study', 'quote': 'a vendor lens applies'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Writer, Inc\., an enterprise AI vendor'), 'Affiliation is documented; its significance is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
