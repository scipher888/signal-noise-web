import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-auditors-right', 'artifact': 'episode', 'type': 'opinion', 'story': 'Benchmark audit', 'quote': 'Husain and Saha are completely right'}


def check(ctx):
    return ctx.need(None, None, 'Editorial agreement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
