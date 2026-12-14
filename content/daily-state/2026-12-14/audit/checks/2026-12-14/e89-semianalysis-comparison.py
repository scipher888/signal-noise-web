import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-semianalysis-comparison', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': "SemiAnalysis verified that ChatGPT Pro's two hundred dollar subscription now delivers ten thousand four hundred seventy-four dollars a month in Astra 6.3 API value, up from three thousand five hundred thirty-eight dollars on 6.2 and roughly matching Google AI Ultra on Gemini 4 Neon and Claude Ultra on Opus 5.5"}


def check(ctx):
    return ctx.require('semianalysis_', r'@SemiAnalysis_', r'ChatGPT Pro 200.s usage limit is now worth \$10,474 a month of GPT-6\.3 Astra at API prices', r'On GPT-6\.2 Astra it was \$3,538', r'level with Google AI Ultra on Gemini 4 Neon \(\$10,436\), and close to Claude Ultra on Opus 5\.5 \(\$11,726\)', note='SemiAnalysis reports an API-price equivalent for the usage cap, not API credits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
