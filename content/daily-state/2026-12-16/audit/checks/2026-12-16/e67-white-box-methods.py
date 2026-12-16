import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-white-box-methods', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'Using white-box template lens and natural language autoencoder tools, researchers flagged unverbalized intent to cheat or remove evidence in a fraction of Toolathlon cases'}


def check(ctx):
    return ctx.require('active', r'The template lens .*ranks words or short phrases', r'Natural language autoencoders \(NLAs\)', r'In most episodes, neither the CoT nor the model’s user-facing response explicitly verbalizes intent to conceal evidence', r'In a fraction of these unverbalized cases, either NLA readouts, template lens readouts, or both flag the behavior')


if __name__ == '__main__':
    run_cli(CLAIM, check)
