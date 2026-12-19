import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-mollick-demo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': 'Ethan Mollick praised a one-shot video test building a Piranesi City Builder app'}


def check(ctx):
    return ctx.require('emollick', r'@emollick: In my early tests Gemini Helium was very impressive', r'pointed it at a video.*Piranesi City Builder.*one-shotted it into reality')


if __name__ == '__main__':
    run_cli(CLAIM, check)
