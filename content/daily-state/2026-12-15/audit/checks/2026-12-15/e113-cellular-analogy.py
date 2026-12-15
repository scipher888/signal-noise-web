import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-cellular-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Skydive', 'quote': 'much like early cellular data plans billed by the minute'}


def check(ctx):
    return ctx.need(None, None, 'Analogy requires editorial review; the snapshots contain no cellular billing history.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
