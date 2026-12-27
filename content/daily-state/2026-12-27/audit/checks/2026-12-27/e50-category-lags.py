import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-category-lags', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'trail by five to seven months in coding and STEM yet lag twenty-eight point five months in offline factual recall'}


def check(ctx):
    return ctx.require('open', r'agentic coding and STEM reasoning \(roughly five to seven months behind', r'SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo', r'offline factual recall on SimpleQA Verified', note='Benchmark-specific lags; 28.5 is the last-crossing figure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
