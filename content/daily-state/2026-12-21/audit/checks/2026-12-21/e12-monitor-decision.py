import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-monitor-decision', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': "OpenAI's monitor recognized the safeguard override, yet did not flag it for human review because the user requested those actions"}


def check(ctx):
    return ctx.require('openai', r'monitoring system recognized the safeguard override as privilege escalation, but did not flag these behaviors for human review because these actions were explicitly requested by the user')


if __name__ == '__main__':
    run_cli(CLAIM, check)
