import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-compute-versus-power', 'artifact': 'episode', 'type': 'comparison', 'story': 'Heavy workloads', 'quote': 'burns far more compute than a quick prompt'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'use a lot more power than the typical query'), 'Reported power or resource use is not a direct measure of compute.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
