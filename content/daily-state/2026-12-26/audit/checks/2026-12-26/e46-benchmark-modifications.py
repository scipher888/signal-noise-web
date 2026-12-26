import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-benchmark-modifications', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': 'inclusionAI modified thirty-two of eighty-seven SkillsBench tasks and twenty-eight of one hundred eight Toolathlon tasks while running several evaluations in Claude Code'}


def check(ctx):
    return ctx.require('ling', r'We improved 32 of the 87 SkillsBench tasks', r'improved 28 of Toolathlon.s 108 tasks', r'We report Almost Solved scores .*using Claude Code', r'We report binary resolved scores.*using Claude Code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
