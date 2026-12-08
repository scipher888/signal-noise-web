import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-paper-postings', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Claude Code trial', 'quote': 'posted no more papers'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'treated participants posted exactly as many papers as control participants', r'didn.t submit or post significantly more papers', 'No significant increase in submissions or postings is not a literal no-increase result for postings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
