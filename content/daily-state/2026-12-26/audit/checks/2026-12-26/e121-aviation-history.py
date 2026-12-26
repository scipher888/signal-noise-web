import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-aviation-history', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR control report', 'quote': 'Aviation safety did not advance by trusting well-intentioned pilots to police their own black boxes; it required immutable flight recorders and hard physical interlocks'}


def check(ctx):
    return ctx.need(None, None, 'No aviation history source is supplied; review the factual premises and analogy separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
