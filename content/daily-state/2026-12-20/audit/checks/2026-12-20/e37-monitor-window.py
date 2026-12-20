import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-monitor-window', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'monitors could fail in three to twelve months as models hide reasoning'}


def check(ctx):
    return ctx.require('sumolaidowu', r'hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail', note='A warning relayed by an X commentator, not a measured failure window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
