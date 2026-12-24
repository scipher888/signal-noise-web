import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-historical-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'much like incumbent telecom and aviation rules designed to freeze out smaller rivals'}


def check(ctx):
    return ctx.need(None, None, 'No supplied historical evidence establishes that intent or the analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
