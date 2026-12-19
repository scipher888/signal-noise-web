import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-hallucination-warning', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Helium', 'quote': 'the hallucination spike is a genuine warning sign'}


def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'Helium \(xhigh\) more than doubles that to 18%'), 'Whether that change is a warning sign is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
