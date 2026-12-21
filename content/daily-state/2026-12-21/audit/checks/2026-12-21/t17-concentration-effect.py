import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-concentration-effect', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'Anthropic pretraining policy', 'quote': "Anthropic's upcoming Opus pretraining block concentrates power"}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'accelerating concentration of extreme power and capabilities into fewer hands.*Delangue posted'), 'Supports attribution of a prediction, not the predicted outcome itself.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
