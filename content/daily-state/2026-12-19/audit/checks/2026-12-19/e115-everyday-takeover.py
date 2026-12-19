import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-everyday-takeover', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': 'fast mid-tier models and permissive local weights are quietly taking over everyday execution'}


def check(ctx):
    return ctx.need(None, None, 'The sources do not provide adoption data to test the asserted trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
