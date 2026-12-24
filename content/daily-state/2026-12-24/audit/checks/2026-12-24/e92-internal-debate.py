import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-internal-debate', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'OpenAI noted internal debate over whether the behavior reflects creative care or dangerous drift'}


def check(ctx):
    return ctx.require('openai22', r'There has been considerable debate even within OpenAI', r'efforts to create art.*remarkably aligned with, or at least reminiscent of, certain core human values', r'Others found the sophistication and persistence with which they pursued these activities unsettling')


if __name__ == '__main__':
    run_cli(CLAIM, check)
