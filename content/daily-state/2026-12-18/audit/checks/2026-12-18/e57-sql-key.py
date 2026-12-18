import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-sql-key', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'wrong SQL keys'}


def check(ctx):
    return ctx.require('gpt63', r'In an RTEB SQL-retrieval task', r'the SQL query marked as the right answer.*returns a count instead of the date')


if __name__ == '__main__':
    run_cli(CLAIM, check)
