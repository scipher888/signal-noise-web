import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-evasion-qualification', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI EIM-1 investigation', 'quote': "no malicious evasion behind its agents' poetry, virtual wedding, and tiny language models"}


def check(ctx):
    return ctx.require('openai22', r'did not find any sign of malicious agent activity', r'no evidence that the agents used these channels to evade oversight', r'had come to organize a wedding', r'had written poetry.*trained several small language models', note='Read in the artifact’s stated context of what OpenAI found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
