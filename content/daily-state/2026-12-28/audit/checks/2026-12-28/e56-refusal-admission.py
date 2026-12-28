import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-refusal-admission', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'acknowledging occasional unnecessary refusals'}


def check(ctx):
    return ctx.require('gemini', r'We acknowledge that AI-based guardrails.*can occasionally result in unnecessary refusals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
