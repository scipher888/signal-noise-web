import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-garman-analogy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'warning the analogy concentrates power in few firms even if Amazon holds back riskiest weights'}


def check(ctx):
    q = ctx.find('snowden', r'At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone')
    return ctx.fail('snowden', q, 'The source reports separate objections and a probable future exception, not the stated causal warning or a defined riskiest-weights policy.') if q else ctx.need('snowden', None, 'Need the distinction between Garman’s analogy objection and Amazon’s possible future release decision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
