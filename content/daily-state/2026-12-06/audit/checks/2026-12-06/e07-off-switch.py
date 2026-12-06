import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-off-switch', 'artifact': 'episode', 'type': 'opinion', 'story': 'Overview', 'quote': 'People want a clear off switch, whether that is a bank identity check stopping a runaway bot or an export rule stopping a rival country.'}


def check(ctx):
    return ctx.need(None, None, 'Interpretation of motivations across stories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
