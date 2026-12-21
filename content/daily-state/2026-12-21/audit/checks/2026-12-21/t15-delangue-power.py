import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-delangue-power', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining policy', 'quote': "Clement Delangue warned Anthropic's upcoming Opus pretraining block concentrates power"}


def check(ctx):
    return ctx.require('anthropic', r'The company.s next Opus model will block work on .LLM pretraining data', r'accelerating concentration of extreme power and capabilities into fewer hands.*Delangue posted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
