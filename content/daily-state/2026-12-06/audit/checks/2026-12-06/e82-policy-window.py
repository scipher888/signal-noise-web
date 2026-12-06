import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-policy-window', 'artifact': 'episode', 'type': 'opinion', 'story': 'Takeaway', 'quote': 'a narrower window to tighten lab credentials and keep diplomacy alive before those temporary brakes wear thin'}


def check(ctx):
    return ctx.need(None, None, 'Editorial recommendation and forecast about the available policy window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
