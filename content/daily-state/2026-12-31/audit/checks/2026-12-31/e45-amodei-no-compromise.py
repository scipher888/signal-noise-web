import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-amodei-no-compromise', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'Dario Amodei posted on X that Anthropic avoided compromise'}


def check(ctx):
    return ctx.require('darioamodei', r'@DarioAmodei:', r'We have avoided being compromised by this week\x27s attacks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
