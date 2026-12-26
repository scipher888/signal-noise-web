import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-douglas-characterization', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Opus training data', 'quote': 'Sholto Douglas called the behavior unintentional rule paranoia'}


def check(ctx):
    return ctx.require('opus', r'Sholto Douglas replied to Wu.*isn.t intentional', r'Douglas says, is.*too paranoid about rules, laws and guardrails', note='Supports the paraphrase, not a verbatim quotation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
