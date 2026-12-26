import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-brittle-bet', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR control report', 'quote': "Relying on a model's good mood when silent exploits slip past classifiers is a brittle bet"}


def check(ctx):
    return ctx.need(None, None, 'Editorial risk judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
