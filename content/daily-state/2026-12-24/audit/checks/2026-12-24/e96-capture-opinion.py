import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-capture-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Federal AI agency', 'quote': 'Asking Washington to license a tiny club of frontier labs, preempt state laws, and eventually cap machine intelligence relative to humans looks like classic regulatory capture dressed up as existential caution'}


def check(ctx):
    return ctx.need('sama', ctx.find('sama', r'focus exclusively on the handful of companies'), 'Regulatory capture is an interpretation; Altman’s preference for national rules does not by itself establish a specific preemption mechanism.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
