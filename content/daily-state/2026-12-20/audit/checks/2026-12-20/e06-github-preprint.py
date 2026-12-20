import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-github-preprint', 'artifact': 'episode', 'type': 'attribution', 'story': 'BSD preprint', 'quote': 'OpenAI publishing a Birch and Swinnerton-Dyer rank conjecture preprint on GitHub'}


def check(ctx):
    return ctx.require('openai', r'OpenAI Math Release preprint', r'github\.com/openai/math/.*preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer')


if __name__ == '__main__':
    run_cli(CLAIM, check)
