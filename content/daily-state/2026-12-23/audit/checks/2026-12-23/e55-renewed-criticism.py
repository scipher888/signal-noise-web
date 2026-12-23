import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-renewed-criticism', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': "Anthropic's effort to highlight Claude in physics ran into renewed criticism over scientific control"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Anthropic pitches Claude dark-matter science amid biology patent and cancellation backlash'), 'The framing establishes contemporaneous backlash, not that the post elicited criticism or that it was renewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
