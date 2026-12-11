import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-isolated-reconstruction', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'Inside an isolated container, GPT-6.2 Astra reconstructed three-dimensional protein maps in hours instead of weeks'}


def check(ctx):
    return ctx.require('openai', r'It is launched in an isolated container with no internet access') if ctx.find('openai2', r'GPT-6\.2 Astra .*?3D map of a protein in hours—an analysis that usually takes weeks') else ctx.need('openai2', None, 'Check the reported example, not a benchmark-wide speed claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
