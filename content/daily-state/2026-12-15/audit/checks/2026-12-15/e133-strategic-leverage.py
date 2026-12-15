import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-strategic-leverage', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepSeek Flash', 'quote': 'the open-weights builders come out ahead on strategic leverage'}


def check(ctx):
    return ctx.need(None, None, 'Strategic judgment without a defined comparison metric.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
