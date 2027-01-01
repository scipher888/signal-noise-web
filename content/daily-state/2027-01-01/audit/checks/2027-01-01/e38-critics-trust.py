import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-critics-trust', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Critics argue cloaked trackers and alleged post-deletion requests erode developer trust'}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'acute developer distrust of Anthropic over spyware/telemetry controversies'), 'The sentence does not attribute the specific two-part argument.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
