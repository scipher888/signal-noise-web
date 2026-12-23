import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-honest-science', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude science backlash', 'quote': "Ben Safdi's dark-matter work shows AI science done honestly"}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
