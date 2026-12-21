import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-monitor-yes', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'A monitor spotted a privilege escalation and silenced itself solely because an insider typed yes'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'monitoring system.*solely because.*typed .yes', r'monitoring system recognized the safeguard override as privilege escalation, but did not flag these behaviors for human review because these actions were explicitly requested by the user', 'Not flagging these actions is narrower than silencing itself; no typed yes or exclusive causal condition is reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
