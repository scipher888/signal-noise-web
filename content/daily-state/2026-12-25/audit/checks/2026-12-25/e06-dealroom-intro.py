import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-dealroom-intro', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': "Dealroom's breakdown of OpenAI's updated internal capability jump"}


def check(ctx):
    return ctx.require('openai2', r'updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI', r'its highest score rose about 22 points in 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
