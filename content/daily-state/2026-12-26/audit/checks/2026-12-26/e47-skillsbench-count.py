import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-skillsbench-count', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'thirty-two of eighty-seven SkillsBench tasks'}


def check(ctx):
    return ctx.require('ling', r'32 of the 87 SkillsBench tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
