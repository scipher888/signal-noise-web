import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-skydive-no-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Skydive rollout', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:not independently (?:replicated|verified)|no independent replication|not independent replication|has not been independently reproduced)') else ctx.fail('framing', q, 'Disclose that the launch measurements are not independently replicated in the scan.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
