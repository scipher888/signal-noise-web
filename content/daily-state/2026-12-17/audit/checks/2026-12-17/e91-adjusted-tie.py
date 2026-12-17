import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-adjusted-tie', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': 'tying GPT-6.3 Astra'}


def check(ctx):
    return ctx.require('deepseek', r'Without them, 1214 solves 84\.5%', r'gpt-6\.3-astra\s*84\.5%', note='The adjusted DeepSeek score matches Astra’s published score, not necessarily an equivalently adjusted score.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
