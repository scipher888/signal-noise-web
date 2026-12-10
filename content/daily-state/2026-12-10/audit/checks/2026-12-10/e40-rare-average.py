import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-rare-average', 'artifact': 'episode', 'type': 'comparison', 'story': 'Heavy workloads', 'quote': 'An average rarely sits above the ninetieth percentile'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'in some cases even above the 90th percentile'), 'The source does not establish how often this happens across distributions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
