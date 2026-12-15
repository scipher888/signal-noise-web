import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-skydive-speed', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Skydive rollout', 'quote': 'claiming 17x to 26x faster action responses'}


def check(ctx):
    return ctx.require('openai', r'Skydive.s response time is 17× faster on our Default tier, or 26× faster on our Fastest tier, compared to using the same model with existing ChatGPT computer use')


if __name__ == '__main__':
    run_cli(CLAIM, check)
