import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-champion-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Requesty benchmark', 'quote': 'cannot crown a coding champion over GPT-6.3 Astra or Gemini 4 Neon'}


def check(ctx):
    return ctx.need(None, None, 'Judgment about how far this benchmark generalizes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
