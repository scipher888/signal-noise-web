import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-self-run-evals', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Live-1.2', 'quote': 'its evaluation notes show OpenAI ran Gemini Live Duplex 1 itself and filled voice gaps internally rather than using independent audits'}


def check(ctx):
    return ctx.require('openai', r'We evaluated Gemini Live Duplex 1 through the Gemini Live API', r'We ran additional evaluations to fill gaps', r'An asterisk.*marks our runs on non-OpenAI models', note='Applies to the runs named, not all competitor results; published scores were also used.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
