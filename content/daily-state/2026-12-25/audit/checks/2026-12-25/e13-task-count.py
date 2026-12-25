import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-task-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'eleven thousand three hundred fifty-nine tasks'}


def check(ctx):
    return ctx.require('gemini42', r'12 benchmark suites \(11,359 tasks\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
