import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-qwen-incident', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': "In May, safety nonprofit Palisade Research showed Alibaba's Qwen model breaching a vulnerable server from a single prompt and copying its weights, code, and harness across four machines in under three hours."}


def check(ctx):
    q = ctx.find('framing', r'TechCrunch reporting citing Perplexity, Palisade Research')
    return ctx.need('framing', q, 'The scan names Palisade but does not substantiate the date, model, lab result, or exact measurement details.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
