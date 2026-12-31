import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-alleged-proxies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'engineers allegedly used personal accounts and proxies like Blackbox AI'}


def check(ctx):
    return ctx.require('synthwavedd', r'According to a new NYT report', r'using personal accounts and API proxies like Blackbox AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
