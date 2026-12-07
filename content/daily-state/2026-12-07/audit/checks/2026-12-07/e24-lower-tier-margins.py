import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-lower-tier-margins', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'on weaker models like GPT-6 Sol, Claude Sonnet 5.5, and DeepSeek V4.1 Flash, first-party harnesses won by five point one to six point seven points'}


def check(ctx):
    return ctx.require('freehand', r'Across all three lower-tier models.*Codex leads Freehand by 5\.7 pp on GPT-6 Sol.*Claude Code leads by 6\.7 pp on Claude Sonnet 5\.5.*DeepSeek Harness leads by 5\.1 pp on DeepSeek V4\.1 Flash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
