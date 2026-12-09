import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-long-overdue', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent Control Compared', 'quote': 'Traceable, short-lived credentials and isolated secret injection are long-overdue plumbing for shared agents.'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'each agent gets its own short-lived credential from its platform'), 'Long-overdue is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
