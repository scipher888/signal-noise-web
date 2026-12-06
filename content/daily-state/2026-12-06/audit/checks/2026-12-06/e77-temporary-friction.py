import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-temporary-friction', 'artifact': 'episode', 'type': 'comparison', 'story': 'Takeaway', 'quote': 'Identity checks and chip bans buy temporary friction, not permanent safety.'}


def check(ctx):
    return ctx.need(None, None, 'Cross-story judgment about how long two different controls will remain effective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
