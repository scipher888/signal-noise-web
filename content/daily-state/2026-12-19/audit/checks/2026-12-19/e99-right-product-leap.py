import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-right-product-leap', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Live-1.2', 'quote': 'full-duplex video and screen sharing is the right product leap'}


def check(ctx):
    return ctx.need(None, None, 'Product judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
