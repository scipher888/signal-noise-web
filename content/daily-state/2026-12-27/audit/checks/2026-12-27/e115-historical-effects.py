import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-historical-effects', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'mostly splintered shared infrastructure without slowing down well-funded incumbents'}


def check(ctx):
    return ctx.need(None, None, 'No supplied evidence measures the historical effects on shared infrastructure or incumbents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
