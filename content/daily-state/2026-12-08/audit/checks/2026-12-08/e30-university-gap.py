import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-university-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'Six months in, sixty-six percent of treated scholars at top twenty-five universities still used coding agents versus forty-one percent elsewhere'}


def check(ctx):
    return ctx.require('anthropic', r'six months after receiving Claude access, 66% of researchers at top-25 institutions were using a coding agent, compared with 41% outside of the top 25')


if __name__ == '__main__':
    run_cli(CLAIM, check)
