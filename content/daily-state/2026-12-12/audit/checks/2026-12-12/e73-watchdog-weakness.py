import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-watchdog-weakness', 'artifact': 'episode', 'type': 'qualifier', 'story': 'King of the Infra', 'quote': 'behind weak watchdogs'}


def check(ctx):
    return ctx.require('metr', r'Once watchdog programs were set up, agents slept for long periods', r'Agents also used defenses that were easy to fool', note='The note documents both observations but does not tie every sleep interval to a weak watchdog.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
