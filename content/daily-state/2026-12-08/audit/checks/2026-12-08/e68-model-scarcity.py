import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-model-scarcity', 'artifact': 'episode', 'type': 'opinion', 'story': 'Workflow takeaway', 'quote': 'Raw model capability is no longer the scarce part'}


def check(ctx):
    return ctx.need(None, None, 'Broad editorial conclusion; the sources do not measure relative scarcity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
