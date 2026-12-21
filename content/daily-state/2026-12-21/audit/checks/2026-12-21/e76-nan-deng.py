import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-nan-deng', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI household spending', 'quote': 'commenter Nan Deng asked whether multi-tool payers merely split the same thirty dollars'}


def check(ctx):
    return ctx.require('a16z', r'\bNan Deng\b', r'does PNC see those households spending more in total, or mostly splitting the same ~\$30 across vendors')


if __name__ == '__main__':
    run_cli(CLAIM, check)
