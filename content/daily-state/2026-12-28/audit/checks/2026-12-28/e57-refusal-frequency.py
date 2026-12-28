import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-refusal-frequency', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'occasional unnecessary refusals'}


def check(ctx):
    return ctx.require('gemini', r'can occasionally result in unnecessary refusals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
