import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-ft-reporting', 'artifact': 'episode', 'type': 'attribution', 'story': 'Research telemetry', 'quote': 'Miles Brundage flagged Financial Times reporting that some senior Anthropic staff argue recursive self-improvement could improve safety through scalable monitoring'}


def check(ctx):
    return ctx.require('miles_brundage', r'some senior \[Anthropic\] staff internally have argued that RSI may in fact be safer', r'humans lack the ability to monitor the systems at scale', r'quoting Financial Times reporting', note='The quote conveys the staff’s rationale as reported, not demonstrated safety gains.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
