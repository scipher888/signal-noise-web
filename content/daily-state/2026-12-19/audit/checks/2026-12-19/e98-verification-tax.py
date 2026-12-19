import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-verification-tax', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Helium', 'quote': 'developers using lower effort tiers for speed will pay a heavy verification tax unless they pair Helium with strict retrieval and checks'}


def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'Helium.s hallucination rate rises further at lower effort levels'), 'The benchmark does not measure production verification costs or the proposed mitigations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
