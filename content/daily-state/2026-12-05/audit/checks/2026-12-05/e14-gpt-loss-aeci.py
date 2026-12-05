import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-gpt-loss-aeci', 'artifact': 'episode', 'type': 'comparison', 'story': 'Loss as a safety gate', 'quote': "In Anthropic's comparison, OpenAI's GPT-4o, o1, and o3 sit at nearly identical pretraining loss while climbing steeply on Anthropic's capability scale"}


def check(ctx):
    return ctx.require('anthropic', r'GPT-4o and o1 were presented as a single point, with a loss of about 0\.904', r'o3[’\x27]s loss was just slightly lower, at 0\.902', r'score on the AECI for these models rose from 127 for GPT-4o, to 142\.5 for o1, and 149 for o3')


if __name__ == '__main__':
    run_cli(CLAIM, check)
