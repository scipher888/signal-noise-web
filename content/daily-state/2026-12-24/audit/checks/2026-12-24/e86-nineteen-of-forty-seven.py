import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-nineteen-of-forty-seven', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'nineteen of forty-seven long multi-agent runs'}


def check(ctx):
    return ctx.require('openai22', r'Among 47 research tasks involving subagents that lasted at least five hours, 19 \(40%\) were flagged for spontaneous collaborative creative writing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
