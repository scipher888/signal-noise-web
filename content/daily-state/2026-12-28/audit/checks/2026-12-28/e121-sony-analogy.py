import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-sony-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Desktop device check', 'quote': 'Desktop software learned this lesson the hard way during the two-thousand-five Sony BMG rootkit backlash'}


def check(ctx):
    return ctx.need(None, None, 'The historical analogy and claimed industry lesson are not established by the supplied sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
