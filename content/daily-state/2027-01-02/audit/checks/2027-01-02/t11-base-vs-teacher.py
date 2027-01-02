import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-base-vs-teacher', 'artifact': 'takeaways', 'type': 'qualifier', 'story': "PewDiePie's Ajax-9B release", 'quote': 'built on Qwen 3.5 9B and DeepSeek V4 Flash'}


def check(ctx):
    return ctx.support_or_contradict('blueemi99', r'using Qwen 3\.5 9B and DeepSeek V4 Flash as (?:the )?base models', r'using Qwen 3\.5 9B as the base and DeepSeek V4 Flash as the teacher', 'Qwen is the base model; DeepSeek is the teacher, not a second base.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
