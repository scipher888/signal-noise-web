import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-rollout-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Titanium', 'quote': "Google's gated Fairwind Beacon rollout is the right call today"}


def check(ctx):
    return ctx.need(None, None, 'Policy judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
