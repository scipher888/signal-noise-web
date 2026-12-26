import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-sojal-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ling-3.3-flash', 'quote': 'claiming it beats Claude Opus five point five Max, Gemini four Neon Max, and GPT-6.2 Sol Max'}


def check(ctx):
    return ctx.require('0x0sojalsec', r'Ling-3\.3-flash: beating Claude Opus 5\.5 Max, Gemini 4 Neon max, GPT-6\.2 sol max', note='Supports what the poster claimed, not the benchmark result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
