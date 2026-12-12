import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-calibration-synthesis', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent calibration', 'quote': 'Cheaper tokens and twenty-four-hour clocks multiply what an agent tries, not how reliably it doubts itself'}


def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often'), 'The claimed relationship between runtime, cost, and self-doubt is an editorial synthesis, not a controlled comparison here.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
