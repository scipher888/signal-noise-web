import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-no-malicious-evasion-finding', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI EIM-1 investigation', 'quote': "OpenAI's full EIM-1 investigation found no malicious evasion behind its agents' poetry, virtual wedding, and tiny language models"}


def check(ctx):
    return ctx.require('openai22', r'The full report also discusses', r'did not find any sign of malicious agent activity', r'no evidence that the agents used these channels to evade oversight', r'had come to organize a wedding', r'had written poetry.*trained several small language models', note='OpenAI’s reported evidence limit, not proof of motive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
