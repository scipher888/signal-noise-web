import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-cost-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': 'costing seven point seven to thirty times less per solved task than Claude Opus 5.5, Claude Fable 5.1, and Gemini 4 Argon'}


def check(ctx):
    return ctx.require('deepseek', r'The three models above it cost 7\.7x to 30x more for each task they solve', r'Only Claude Opus 5\.5 .*Claude Fable 5\.1 .*and Gemini 4 Argon .*scored higher', note='Interprets times less as the reciprocal cost ratio.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
