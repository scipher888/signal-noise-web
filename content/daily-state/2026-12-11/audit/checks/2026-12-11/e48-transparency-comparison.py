import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-transparency-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Model Seven evaluation', 'quote': 'Anthropic still withholds the granular public data that OpenAI and Google release'}


def check(ctx):
    q = ctx.find('ramez', r'We.re still waiting for detailed data from Anthropic that OpenAI and Google have released')
    return ctx.need('ramez', q, 'The source supports Naam’s claim about lack of disclosure, not an independently verified comparison or deliberate withholding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
