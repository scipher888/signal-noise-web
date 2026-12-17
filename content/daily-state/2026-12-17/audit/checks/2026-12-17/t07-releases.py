import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-releases', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI safety lawsuit', 'quote': 'GPT-5.6 Sol and Muse Spark shipped'}


def check(ctx):
    return ctx.require('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released', note='The supplied release assertion is from the attributed commentator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
