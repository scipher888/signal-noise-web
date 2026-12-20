import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-output-per-dollar', 'artifact': 'episode', 'type': 'opinion', 'story': 'API costs and quotas', 'quote': 'buyers should optimize for verified output per dollar rather than lab loyalty'}


def check(ctx):
    return ctx.need(None, None, 'Normative recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
