import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-offline-recall-metric', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Open-model frontier gap', 'quote': 'offline factual recall'}


def check(ctx):
    return ctx.require('open', r'offline factual recall \(SimpleQA Verified\)|offline factual recall on SimpleQA Verified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
