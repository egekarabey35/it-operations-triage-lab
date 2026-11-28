# IT Operations Triage Lab
AI-assisted educational portfolio implementation for junior IT operations and cloud support. Not commercial experience.
Run `python3 -m unittest discover -s tests -v`. Start a loopback test service with `python3 -m http.server 8080 --bind 127.0.0.1`, then run `python3 triage.py http://127.0.0.1:8080/` in a second terminal.
DNS → TCP → HTTP; JSON diagnostics and exit status. Use only authorized systems. DNS resolver timeout is OS-dependent. No paid cloud services needed.
