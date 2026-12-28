import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-gemini-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini cryptanalysis guardrails', 'quote': 'Google DeepMind added cryptanalysis guardrails to Gemini Carbon and Neon following a federal post-quantum advisory, acknowledging occasional unnecessary refusals'}


def check(ctx):
    return ctx.require('gemini', r'December 27, 2026 Models', r'Earlier this month.*December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)', r'We acknowledge.*can occasionally result in unnecessary refusals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
