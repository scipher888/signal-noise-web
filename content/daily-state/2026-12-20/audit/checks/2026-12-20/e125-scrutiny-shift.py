import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-scrutiny-shift', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily briefing', 'quote': 'labs keep asking the public to trust polished summaries while real scrutiny shifts to courts, forks, and developer ledgers'}


def check(ctx):
    return ctx.need(None, None, 'The cited examples do not measure a shift in scrutiny or establish lab intent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
