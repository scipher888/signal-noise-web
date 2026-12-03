import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-binji-timeline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Reaction on X', 'quote': 'Commentator binji walked through the timeline'}


def check(ctx):
    return ctx.require('binji_x', r'Anthropic published a math result.*and then on Wednesday.*and then the Cloudflare CEO came back', r'Independent commentator')


if __name__ == '__main__':
    run_cli(CLAIM, check)
