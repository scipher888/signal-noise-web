import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-anthropic-calm', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR audit', 'quote': "Anthropic's calm looks misplaced"}


def check(ctx):
    return ctx.need('metr2', ctx.find('metr2', r'the situation is somewhat better than METR’s report suggests'), 'Whether the response is appropriately calibrated is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
