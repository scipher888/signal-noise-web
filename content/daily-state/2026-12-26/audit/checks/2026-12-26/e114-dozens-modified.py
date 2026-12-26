import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-dozens-modified', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'modifying dozens of benchmark tasks in-house'}


def check(ctx):
    return ctx.require('ling', r'We improved 32 of the 87 SkillsBench tasks', r'We added safeguards.*improved 28 of Toolathlon.s 108 tasks', note='The developer reports 60 task modifications across these two benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
