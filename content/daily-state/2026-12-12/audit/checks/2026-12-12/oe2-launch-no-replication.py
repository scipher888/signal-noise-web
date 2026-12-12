import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-launch-no-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Astra launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    p = r'not independently (?:replicated|verified)|no independent replication|not independent replication|OpenAI.s (?:own )?internal (?:tests|benchmarks|evaluations)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish internal figures from independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
