import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-confident-skipped-step', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'a voice model speaking fluidly over missed frames can sound dead certain while claiming a skipped step succeeded'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'claiming you completed a step you actually skipped'), 'The source confirms possible skipped-step errors but does not establish perceived certainty or link those errors to missed frames.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
