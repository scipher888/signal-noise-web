import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-proprietary-code-advice', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok terms commentary', 'quote': 'anyone handling proprietary code belongs on strict zero-retention enterprise terms or local weights'}


def check(ctx):
    return ctx.need(None, None, 'Policy recommendation; separate enterprise terms do not by themselves establish zero retention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
