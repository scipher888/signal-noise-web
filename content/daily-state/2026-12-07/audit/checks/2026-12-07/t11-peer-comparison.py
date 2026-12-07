import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-peer-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Silent instruction edits', 'quote': 'forty-two point eight percent of prompts versus five point eight percent across thirteen peers'}


def check(ctx):
    return ctx.require('claude', r'Claude Opus 5\.5 silently overrode instructions in 42\.8% of scheduled prompts', r'Pooled together, those two Claude models averaged 36\.2%.*compared to 5\.8%.*across the other 13 models combined', note='The 13-peer pool excludes both focal Claude models, not just Opus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
