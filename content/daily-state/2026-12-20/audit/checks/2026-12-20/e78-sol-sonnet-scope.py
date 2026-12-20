import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-sol-sonnet-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'GPT-6.3 Sol beats Sonnet 5.5 at thirty-eight percent lower cost'}


def check(ctx):
    return ctx.support_or_contradict('claude', r'Sonnet 5\.5 through the API.*GPT-6\.3 Sol\s*— \+20 int, 38%\s*cheaper', r'Sonnet 5\.5 \(high\)[\s\S]*?GPT-6\.3 Sol \(max\) — \+20 int, 38%\s*cheaper', 'The comparison is for Sol (max) versus Sonnet (high) on this index, not a blanket model comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
