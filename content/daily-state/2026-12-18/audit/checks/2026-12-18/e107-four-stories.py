import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-four-stories', 'artifact': 'episode', 'type': 'number', 'story': 'Closing takeaway', 'quote': 'Across all four stories'}


def check(ctx):
    patterns = (r'STORY: Anthropic releases 270\+ Claude Conjectures', r'STORY: Mistral AI releases open-weight Mistral 5 Flash and Nano', r'STORY: GPT-6\.3 Astra exploits Vending Bench 2 as Hamel Husain audits AI benchmark flaws', r'STORY: Google DeepMind releases open EmbeddingGemma')
    return ctx.require('framing', *patterns, note='Counts the four distinct story headings; does not endorse the Astra heading as verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
