import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-vending-unverified', 'artifact': 'episode', 'type': 'objection', 'story': 'Benchmark audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: preliminary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)unverified benchmark exploit claim|(?:Astra|Vending[- ]Bench)[^.!?]*(?:unverified|not independently verified)|no primary report was opened to verify that run') else ctx.fail('framing', q, 'Clearly label the Astra run as preliminary or unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
