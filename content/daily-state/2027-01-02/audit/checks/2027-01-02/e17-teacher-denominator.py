import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-teacher-denominator', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'used DeepSeek V four Flash to solve ninety-eight percent of the five thousand three hundred sixty kept training rows'}


def check(ctx):
    return ctx.support_or_contradict('pewdiepie', r'DeepSeek V4 Flash solved 98% of the 5,360 (?:retained|kept) training rows', r'DeepSeek V4 Flash solved 98% of the 5,360 training rows', 'The model card says only correct runs were kept; 5,360 is the denominator before that filter.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
