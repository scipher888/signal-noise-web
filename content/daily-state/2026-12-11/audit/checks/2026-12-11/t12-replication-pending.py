import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-replication-pending', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'awaiting independent replication'}


def check(ctx):
    return ctx.require('framing', r'Company-reported benchmark with Ligo Biosciences; not independent replication', note='The supplied scan treats this as company reporting, not independently replicated evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
