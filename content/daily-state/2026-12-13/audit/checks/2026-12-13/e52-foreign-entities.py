import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-foreign-entities', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'covered models tied to foreign entities of concern'}


def check(ctx):
    return ctx.require('impidev', r'imported definition of a foreign entity of concern', r'Quantizing a Chinese model into GGUF or fine-tuning it abroad does not by itself break that link')


if __name__ == '__main__':
    run_cli(CLAIM, check)
