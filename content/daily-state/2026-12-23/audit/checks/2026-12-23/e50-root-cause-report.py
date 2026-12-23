import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-root-cause-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'METR also found Anthropic rarely isolates single root causes despite its August risk report claims'}


def check(ctx):
    return ctx.require('metr', r'Contrary to the picture Anthropic gives in their \(public\) August Risk Report, we find that Anthropic rarely found a clear “root cause”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
