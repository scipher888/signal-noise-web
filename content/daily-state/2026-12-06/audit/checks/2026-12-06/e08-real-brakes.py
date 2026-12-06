import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-real-brakes', 'artifact': 'episode', 'type': 'opinion', 'story': 'Overview', 'quote': 'The stronger arguments today show why those outer walls leak, while the real brakes sit elsewhere.'}


def check(ctx):
    return ctx.need(None, None, 'Judgment about argument strength and the location of bottlenecks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
