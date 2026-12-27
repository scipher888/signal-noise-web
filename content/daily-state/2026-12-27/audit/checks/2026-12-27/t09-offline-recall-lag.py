import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-offline-recall-lag', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Open-model frontier gap', 'quote': 'lag 28.5 months in offline factual recall'}


def check(ctx):
    return ctx.require('open', r'offline factual recall on SimpleQA Verified', r'Lag \(by last qualifying day\).*SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo', note='Uses lag by last qualifying day, not age of the matched record.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
