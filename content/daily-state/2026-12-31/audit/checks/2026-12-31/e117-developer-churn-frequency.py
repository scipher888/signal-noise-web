import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-developer-churn-frequency', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'Developers rarely abandon a favorite coding tool over one misstep'}


def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'finally left Anthropic for good'), 'One departure does not establish frequency across developers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
