import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-engineering-trust', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'developers can adapt to an explicit refusal, whereas quietly cutting reasoning budgets or swapping models mid-session breaks every engineering intuition a user builds around a tool'}


def check(ctx):
    return ctx.need('addysein2441', ctx.find('addysein2441', r'A blunt .I can.t do this. wastes 10 seconds'), 'Anecdotal contrast; the universal impact on users is not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
