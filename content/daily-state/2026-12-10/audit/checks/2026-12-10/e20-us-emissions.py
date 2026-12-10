import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-us-emissions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Median emissions', 'quote': 'At United States sites'}


def check(ctx):
    return ctx.require('openai', r'Indirect water and emissions are analyzed for U\.S\. sites only')


if __name__ == '__main__':
    run_cli(CLAIM, check)
