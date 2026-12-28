import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-threshold', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'whether frontier models are already crossing a threshold where automated proof search breaks widely deployed encryption faster than the world can migrate to post-quantum standards'}


def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'urging an accelerated migration to post-quantum encryption'), 'The source gives no comparative timelines and the artifact poses a question.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
