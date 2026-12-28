import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-lab-sequence', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'following Anthropic on December eighth and OpenAI on December seventeenth'}


def check(ctx):
    return ctx.require('superalesha2', r'Anthropic was first to ban this on December 8th', r'OpenAI followed suit on December 17th', r'On December 27th DeepMind published a blog post', note='Dates are reported by Fateev; no Anthropic or OpenAI announcement is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
