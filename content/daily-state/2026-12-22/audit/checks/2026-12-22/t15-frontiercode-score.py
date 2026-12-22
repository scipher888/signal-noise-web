import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-frontiercode-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic Claude', 'quote': '57.6% on FrontierCode 2.0 Main'}


def check(ctx):
    return ctx.require('anthropic', r'Opus 5\.6Sonnet 5\.6GPT-6\.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2\.0 MainAgentic codingFrontierCode 2\.0 Main57\.6%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
