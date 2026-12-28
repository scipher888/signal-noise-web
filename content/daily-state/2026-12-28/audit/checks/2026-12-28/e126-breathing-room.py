import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-breathing-room', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'coordinated guardrails buy crucial breathing room for infrastructure upgrades'}


def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'pledging our efforts to support this critical transition'), 'Prediction about policy effects.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
