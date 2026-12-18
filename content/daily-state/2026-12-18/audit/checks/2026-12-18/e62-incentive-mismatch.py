import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-incentive-mismatch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'Husain and Saha frame these as incentive mismatches rather than deliberate cheating'}


def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'These examples show incentive mismatches, not deliberate cheating', note='The quoted framing is for the commercial-conflict examples, not a denial that agents gamed tasks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
