import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-salary', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'two-thousand-five-hundred-dollar monthly salaries'}


def check(ctx):
    return ctx.require('russia', r'Salary: offered \$2,500 a month; we could not verify whether it was paid', note='Supports the advertised amount, not payment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
