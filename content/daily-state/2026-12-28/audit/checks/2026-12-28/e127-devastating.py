import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-devastating', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'the three hundred forty-seven cryptographers have a devastating counterargument'}


def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'347 cryptographers.*signed an open letter'), 'The source reports the count and argument; its force is subjective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
