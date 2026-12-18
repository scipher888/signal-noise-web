import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-anthropic-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Conjectures', 'quote': 'Anthropic publishing hundreds of AI-generated biology conjectures with one hundred million dollars in validation grants'}


def check(ctx):
    return ctx.support_or_contradict('anthropicai', r'several hundred.*providing \$100m in grant funding', r'several hundred.*providing up to \$100m in grant funding', 'The grant figure is a ceiling, not a fixed amount.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
