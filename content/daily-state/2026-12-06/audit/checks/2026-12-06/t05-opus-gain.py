import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-opus-gain', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'AI self-replication', 'quote': '81 percent of the time, up from 6 percent for Opus 4'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'benchmark claims not independently replicated here'), 'Verify the two model-specific rates and that the evaluations are comparable.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
