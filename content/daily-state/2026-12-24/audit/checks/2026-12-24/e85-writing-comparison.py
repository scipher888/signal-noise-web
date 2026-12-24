import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-writing-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'EIM-1 retrospective', 'quote': 'spontaneous creative writing occurred in nineteen of forty-seven long multi-agent runs versus zero across twenty-two runs given strict professional instructions'}


def check(ctx):
    q = ctx.find('openai22', r'Across these runs, we observed no sustained creative or romantic exchanges')
    return ctx.fail('openai22', q, 'The 19/47 figure counts flagged spontaneous collaborative writing; the 22-run result rules out observed sustained exchanges, not all spontaneous writing.') if q else ctx.need('openai22', None, 'Need comparable outcome definitions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
