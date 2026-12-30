import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-mutable-guarantees', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic telemetry and retention', 'quote': 'labs cannot ask businesses to build core workflows on mutable privacy guarantees'}


def check(ctx):
    return ctx.need(None, None, 'Normative recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
