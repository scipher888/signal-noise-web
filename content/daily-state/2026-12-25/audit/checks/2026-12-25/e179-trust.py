import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e179-trust', 'artifact': 'episode', 'type': 'opinion', 'story': 'Conclusion', 'quote': 'trust now belongs to whoever shows the receipts'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
