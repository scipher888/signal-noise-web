import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-locks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'CBRN and anti-distillation locks stay on'}


def check(ctx):
    return ctx.require('gemini', r'\(CBRN\) threats as well as anti-distillation remain active across the stack')


if __name__ == '__main__':
    run_cli(CLAIM, check)
