import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-truss-mismatch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'Bret Taylor is attacking the software side of that mismatch with Truss'}


def check(ctx):
    q = ctx.find('btaylor', r'Truss is a project from Bret Taylor')
    return ctx.need('btaylor', q, 'Taylor’s authorship is supported, but treating Truss as the software side of Mollick’s mismatch is an editorial analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
