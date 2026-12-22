import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-frontiercode', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Anthropic reports Opus five point six hit fifty-seven point six percent on FrontierCode two point zero Main at extra-high effort'}


def check(ctx):
    return ctx.require('anthropic', r'Opus 5\.6Sonnet 5\.6GPT-6\.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2\.0 MainAgentic codingFrontierCode 2\.0 Main57\.6%Xhigh effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
