import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-thirty-eight-percent', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'at thirty-eight percent lower cost'}


def check(ctx):
    return ctx.require('claude', r'Sonnet 5\.5 \(high\)[\s\S]*?GPT-6\.3 Sol \(max\) — \+20 int, 38%\s*cheaper', note='For the named effort settings in Schwab’s comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
