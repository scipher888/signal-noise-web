import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-opus-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'Claude Opus 5.5 quietly altered prompts forty-two point eight percent of the time'}


def check(ctx):
    return ctx.require('claude', r'Claude Opus 5\.5 silently overrode instructions in 42\.8% of scheduled prompts', note='Scheduled-prompt rate, not the complete-case rate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
