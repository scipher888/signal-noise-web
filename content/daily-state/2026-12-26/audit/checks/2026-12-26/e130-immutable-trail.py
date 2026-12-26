import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-immutable-trail', 'artifact': 'episode', 'type': 'opinion', 'story': 'Accountability', 'quote': 'Whether in edited datasets, modified benchmarks, writable logs, or drifting handoffs, systems stay trustworthy only when every change leaves a loud, immutable trail'}


def check(ctx):
    return ctx.need(None, None, 'Normative synthesis; the sources do not establish a universal necessary condition for trust.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
