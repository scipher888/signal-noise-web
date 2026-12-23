import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-no-readable-cot', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR audit', 'quote': 'Model seven solved tough tasks without readable chains of thought'}


def check(ctx):
    return ctx.require('metr', r'Model 7 also could often solve hard puzzles without CoT')


if __name__ == '__main__':
    run_cli(CLAIM, check)
