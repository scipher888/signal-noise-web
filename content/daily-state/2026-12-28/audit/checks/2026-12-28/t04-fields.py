import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-fields', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'across 136 fields'}


def check(ctx):
    return ctx.require('claude2', r'executed 153 native system queries and assembled an 8,291-byte report spanning 136 distinct fields')


if __name__ == '__main__':
    run_cli(CLAIM, check)
