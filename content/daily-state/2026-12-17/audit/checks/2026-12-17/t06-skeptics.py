import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-skeptics', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI safety lawsuit', 'quote': 'skeptics argue prior catastrophic predictions failed to materialize when GPT-5.6 Sol and Muse Spark shipped'}


def check(ctx):
    q = ctx.find('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released and nothing actually happened')
    return ctx.need('krishnanrohit', q, 'The scan supplies one named skeptic making this argument; verify the plural attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
