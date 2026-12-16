import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-parallel-search', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent scaling', 'quote': 'Running forty-three thousand concurrent agents clearly compresses parallel search on code and cancer-gene checks'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'our most-used internal agent platform had about 43,000 agents running at any one time'), 'Platform concurrency is not the team size or causal effect in the examples.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
