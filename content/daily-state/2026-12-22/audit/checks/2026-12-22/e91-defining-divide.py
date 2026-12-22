import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-defining-divide', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini commentary', 'quote': 'The defining divide ahead is not raw model capability, but who holds the keys and sets the rules for what those capabilities are allowed to build'}


def check(ctx):
    return ctx.need(None, None, 'Prediction and framing judgment, not a source-verifiable fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
