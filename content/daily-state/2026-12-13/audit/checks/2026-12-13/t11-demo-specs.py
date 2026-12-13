import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-demo-specs', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Offline Ergo demo', 'quote': "Ken Rheingans showed Amazon's 1.1-trillion-parameter Ergo model running completely offline on a $499 Costco laptop with 16 gigabytes of memory"}


def check(ctx):
    return ctx.require('open', r'Ken Rheingans · December 10, 2026', r'I bought it new on sale at Costco for \$499.*an\s+Acer Aspire Go 15 with 16 GB of memory', r'I adapted my streaming engine to it and ran\s+Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
