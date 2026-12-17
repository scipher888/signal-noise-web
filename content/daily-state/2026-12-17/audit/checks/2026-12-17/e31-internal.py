import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-internal', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'Cyber Range and AI red-teaming tests use internal benchmarks'}


def check(ctx):
    return ctx.require('gemini', r'our internal Cyber Range Investigation benchmark', r'We evaluate this capability on two internal benchmarks.*indirect prompt injection.*cyber-related jailbreaks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
