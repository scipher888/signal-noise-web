import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-mandiant', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Titanium', 'quote': 'in a Mandiant test, Titanium matched senior red-team benchmarks in under two hours'}


def check(ctx):
    return ctx.require('gemini', r'Mandiant evaluated Titanium.*isolated test environment', r'under two hours, matching senior red-team performance benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
