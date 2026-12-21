# Bapun's Center for Academic Excellence

A responsive academic support website built with Python and Flask. Update the
center's introduction and programs in
[`src/pradeep_pers/profile.py`](src/pradeep_pers/profile.py).

## Learning content

The Mathematics & Science program includes a practical example of inertia:
why passengers continue moving forward when a car stops suddenly, and how a
seat belt helps bring them to rest with the car. This site can grow into a
knowledge base by adding more topic explanations and real-world examples.

## Run locally

```bash
python -m pip install -e .
pradeep-pers
```

Then open http://127.0.0.1:8000. You can choose a different address with:

```bash
pradeep-pers --host 0.0.0.0 --port 8080
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Deploy to Render

The included [`render.yaml`](render.yaml) configures a free public web service.
Connect this GitHub repository in Render and create a Blueprint from the
repository to deploy it. Contact information is intentionally omitted from the
public site for now; add confirmed details to `profile.py` and the contact
section in the template when they are ready.
