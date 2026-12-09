import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-sharp-divide', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent Control Compared', 'quote': 'Looking across both releases reveals a sharp divide over where control should live.'}


def check(ctx):
    return ctx.need(None, None, 'The sharpness of the contrast is editorial; the proposals address different layers and can coexist.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
