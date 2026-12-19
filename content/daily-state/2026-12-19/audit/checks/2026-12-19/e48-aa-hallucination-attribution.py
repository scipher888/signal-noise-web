import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-aa-hallucination-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': 'Artificial Analysis flagged hallucinations jumping from eight percent on Hydrogen to eighteen percent at extra high and fifty-nine percent at minimal'}


def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%', r'Helium.s hallucination rate.*59% at minimal')


if __name__ == '__main__':
    run_cli(CLAIM, check)
