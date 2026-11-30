import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-three-today', 'artifact': 'episode', 'type': 'number', 'story': 'Agent memory', 'quote': 'Three launches today'}


def check(ctx):
    return ctx.require('framing', r'STORY: Alibaba Qwen releases', r'STORY: Bottega open-sources', r'STORY: Selûne v0\.2\.0 ships', r'(?:all three|three launches).*(?:today|30 Nov)', note='Three scan entries do not by themselves date three launches.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
