import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-project-award', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'awarding one hundred twenty thousand dollars in cash plus one hundred thousand dollars in Claude credits per approved project'}


def check(ctx):
    return ctx.require('claude', r'Each accepted project will get an initial award of \$120,000 in cash', r'each project will receive an additional \$100,000 in Claude credits')


if __name__ == '__main__':
    run_cli(CLAIM, check)
