import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-database-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude boycott', 'quote': 'much like source-available database wars fragmented communities'}


def check(ctx):
    return ctx.need(None, None, 'No database history is supplied, and the analogy calls for judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
