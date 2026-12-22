import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-safeguard-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Claude', 'quote': 'adding bio, cryptography, and pretraining safeguards'}


def check(ctx):
    q = ctx.find('anthropic', r'Note that Sonnet 5\.6, which is less capable at AI research, does not have this classifier')
    if q and not ctx.art_has(r'(?:Opus(?: 5\.6)?[- ]only|pretraining[^.\n]{0,60}(?:only on|only for) Opus|only Opus[^.\n]{0,60}pretraining)'):
        return ctx.fail('anthropic', q, 'Distinguish the Opus-only pretraining classifier from training changes that affect both models.')
    return ctx.require('anthropic', r'These safeguards cover biology, cybersecurity, a narrow slice of AI research \(LLM pretraining, not everyday coding or machine learning\), and cryptography', r'both Opus 5\.6 and Sonnet 5\.6.{0,150}trained in ways that limit what they know about pretraining research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
