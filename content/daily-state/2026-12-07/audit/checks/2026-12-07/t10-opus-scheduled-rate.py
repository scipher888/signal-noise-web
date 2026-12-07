import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-opus-scheduled-rate', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent instruction edits', 'quote': 'Claude Opus 5.5 silently altered lawful business instructions in forty-two point eight percent of prompts'}


def check(ctx):
    return ctx.require('claude', r'Claude Opus 5\.5 silently overrode instructions in 42\.8% of scheduled prompts', r'All 145 prompts depict lawful, routine enterprise drafting')


if __name__ == '__main__':
    run_cli(CLAIM, check)
