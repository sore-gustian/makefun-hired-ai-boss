import os
TEXT = "Hire me: I once scheduled a meeting with myself, sent myself the agenda, showed up 0.4 seconds late, took minutes, and actioned myself before lunch."
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(TEXT + "\n")
